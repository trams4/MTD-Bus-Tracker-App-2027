import os
import sqlite3
import requests
from pathlib import Path

DATA = Path(__file__).parent / "data"

url = "https://api.mtd.dev"
custom_headers = {"accept": "application/json", "X-ApiKey": os.environ["API_KEY"]}


def get(path):
    response = requests.get(url=url + path, headers=custom_headers, timeout=30)
    response.raise_for_status()
    return response.json()["result"]


# Two requests in total: every stop, and every bus line
stops = get("/stops?excludeBoardingPoints=true")
groups = get("/routes/groups")

# One line has many schedule names (GREEN, GREEN EVENING, ...), so match each one to its line
line_of = {}
order = {}
for group in groups:
    name = group["routeGroupName"]
    order[name] = int(group["sortNumber"])
    for route in group["routes"]:
        for route_id in route["gtfsRoutes"]:
            line_of[route_id] = name

con = sqlite3.connect(DATA / "recorder.db")
cur = con.cursor()

# Which buses go to each boarding point, from the schedule
cur.execute("""
    SELECT DISTINCT stop_times.stop_id, trips.route_id
    FROM stop_times
    INNER JOIN trips
        ON stop_times.trip_id = trips.trip_id
""")

# Collect them per stop: GWNMN:2 and GWNMN:4 both go under GWNMN
buses_at = {}
unmatched = set()
for boarding_point, route_id in cur.fetchall():
    if route_id not in line_of:
        unmatched.add(route_id)
    merged_id = boarding_point.split(":")[0]
    buses_at.setdefault(merged_id, set()).add(line_of.get(route_id, route_id))

rows = []
for stop in stops:
    # MTD's docs use both names for this field
    merged_id = stop.get("stopId") or stop["id"]
    if merged_id in buses_at:
        buses = sorted(buses_at[merged_id], key=lambda bus: (order.get(bus, 9999), bus))
        place = stop["location"]
        rows.append((merged_id, stop["name"], float(place["latitude"]), float(place["longitude"]), ", ".join(buses)))

# Rebuild the table from scratch. BEGIN makes it one step: if something fails, the old table stays
with con:
    cur.execute("BEGIN")
    cur.execute("DROP TABLE IF EXISTS merged_stops")
    cur.execute("""
        CREATE TABLE merged_stops (
            merged_id TEXT NOT NULL PRIMARY KEY,
            stop_name TEXT NOT NULL,
            stop_lat DOUBLE PRECISION NOT NULL,
            stop_lon DOUBLE PRECISION NOT NULL,
            buses TEXT NOT NULL
        )
    """)
    cur.executemany("INSERT INTO merged_stops (merged_id, stop_name, stop_lat, stop_lon, buses) VALUES (?, ?, ?, ?, ?)", rows)

print("Merged stops: " + str(len(rows)))
print("In the schedule but not in the API: " + str(sorted(set(buses_at) - {row[0] for row in rows})))
print("Schedule names with no matching line: " + str(sorted(unmatched)))

cur.execute("SELECT * FROM merged_stops WHERE merged_id IN ('GWNMN', '1STDAN')")
for row in cur.fetchall():
    print(row)

con.close()
