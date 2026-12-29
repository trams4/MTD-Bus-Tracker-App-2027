from google.transit import gtfs_realtime_pb2
import sqlite3
import time
from pathlib import Path

DATA = Path(__file__).parent / "data"

feed = gtfs_realtime_pb2.FeedMessage()
with open("feed.pb", mode="rb") as file:
    feedpbr = file.read()
feed.ParseFromString(feedpbr)

con = sqlite3.connect(DATA / "buses.db")
with con:
    cur = con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS buses (
        start_date TEXT NOT NULL, 
        trip_id TEXT NOT NULL,
        route_id TEXT NOT NULL,
        stop_sequence INTEGER NOT NULL,
        stop_id TEXT NOT NULL,
        arrival INTEGER,
        departure INTEGER,
        feed_timestamp INTEGER,
        received_at INTEGER,
        PRIMARY KEY (start_date, trip_id, stop_sequence)
    )
""")

cur_time = int(time.time())

for ent in feed.entity:

    for seq in ent.trip_update.stop_time_update:
        cur.execute("INSERT OR REPLACE INTO buses (start_date, trip_id, route_id, stop_sequence, stop_id, arrival, departure, feed_timestamp, received_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", 
                    (ent.trip_update.trip.start_date, ent.trip_update.trip.trip_id, ent.trip_update.trip.route_id, seq.stop_sequence, seq.stop_id, seq.arrival.time, seq.departure.time, feed.header.timestamp, cur_time))

con.commit()

cur.execute("SELECT COUNT(*) FROM buses")
print(cur.fetchone())


con.close()


