import csv
import sqlite3
from pathlib import Path

DATA = Path(__file__).parent / "data"

con = sqlite3.connect(DATA / "recorder.db")
with con:
    cur = con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS stops (
        stop_id TEXT NOT NULL PRIMARY KEY,
        stop_name TEXT NOT NULL,
        stop_lat DOUBLE PRECISION,
        stop_lon DOUBLE PRECISION
    )
""")

with open(DATA / "stops.txt", mode="r", newline="") as file: 
    stops1 = csv.DictReader(file)

    for row in stops1:
        cur.execute("INSERT OR REPLACE into stops (stop_id, stop_name, stop_lat, stop_lon) VALUES (?, ?, ?, ?)", (row["stop_id"], row["stop_name"], row["stop_lat"], row["stop_lon"]))

con.commit()


cur.execute("""
    CREATE TABLE IF NOT EXISTS trips (
        trip_id TEXT NOT NULL PRIMARY KEY,
        route_id TEXT NOT NULL,
        service_id TEXT NOT NULL,
        trip_headsign TEXT NOT NULL
    )
""")

with open(DATA / "trips.txt", mode="r", newline="") as file:
    trips1 = csv.DictReader(file)

    for row in trips1:
        cur.execute("INSERT OR REPLACE into trips (trip_id, route_id, service_id, trip_headsign) VALUES (?, ?, ?, ?)", (row["trip_id"], row["route_id"], row["service_id"], row["trip_headsign"]))

con.commit()

cur.execute("""
    CREATE TABLE IF NOT EXISTS stop_times (
        trip_id TEXT NOT NULL,
        stop_sequence INTEGER NOT NULL,
        stop_id TEXT NOT NULL,
        arrival_time TEXT NOT NULL,
        PRIMARY KEY (trip_id, stop_sequence)
    )
""")

with open(DATA / "stop_times.txt", mode="r", newline="") as file:
    times1 = csv.DictReader(file)

    for row in times1:
        cur.execute("INSERT OR REPLACE into stop_times (trip_id, stop_sequence, stop_id, arrival_time) VALUES (?, ?, ?, ?)", (row["trip_id"], row["stop_sequence"], row["stop_id"], row["arrival_time"]))

con.commit()

cur.execute("""
    CREATE TABLE IF NOT EXISTS calendar (
        service_id TEXT NOT NULL PRIMARY KEY,
        monday INTEGER NOT NULL,
        tuesday INTEGER NOT NULL,
        wednesday INTEGER NOT NULL,
        thursday INTEGER NOT NULL,
        friday INTEGER NOT NULL,
        saturday INTEGER NOT NULL,
        sunday INTEGER NOT NULL,
        start_date TEXT NOT NULL,
        end_date TEXT NOT NULL
    )
""")

with open(DATA / "calendar.txt", mode="r", newline="") as file:
    calendar1 = csv.DictReader(file)

    for row in calendar1:
        cur.execute("INSERT OR REPLACE into calendar (service_id, monday, tuesday, wednesday, thursday, friday, saturday, sunday, start_date, end_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (row["service_id"], row["monday"], row["tuesday"], row["wednesday"], row["thursday"], row["friday"], row["saturday"], row["sunday"], row["start_date"], row["end_date"]))

con.commit()

cur.execute("""
    CREATE TABLE IF NOT EXISTS calendar_dates (
        service_id TEXT NOT NULL,
        date TEXT NOT NULL,
        exception_type INTEGER NOT NULL,
        PRIMARY KEY (service_id, date)
    )
""")

with open(DATA / "calendar_dates.txt", mode="r", newline="") as file:
    dates1 = csv.DictReader(file)

    for row in dates1:
        cur.execute("INSERT OR REPLACE into calendar_dates (service_id, date, exception_type) VALUES (?, ?, ?)", (row["service_id"], row["date"], row["exception_type"]))

con.commit()
