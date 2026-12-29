import sqlite3
from pathlib import Path

DATA = Path(__file__).parent / "data"


con = sqlite3.connect(DATA / "recorder.db")
with con:
    cur = con.cursor()

stop = "IU:1"
today = "20261223"

cur.execute("""
    SELECT stop_times.arrival_time, trips.route_id, trips.trip_headsign
    FROM stop_times
    INNER JOIN trips
        ON stop_times.trip_id = trips.trip_id
    INNER JOIN calendar_dates
        ON trips.service_id = calendar_dates.service_id
    WHERE stop_times.stop_id = ? AND calendar_dates.date = ?
    ORDER BY stop_times.arrival_time
""", (stop, today))

rows = cur.fetchall()

for row in rows:
    print(row[0] + " " + row[1] + " " + row[2])

print("Number of buses: " + str(len(rows)))

con.close()
