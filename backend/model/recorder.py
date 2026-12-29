from google.transit import gtfs_realtime_pb2
from google.protobuf.message import DecodeError
import sqlite3
import requests
import time
from pathlib import Path

DATA = Path(__file__).parent / "data"

url = "https://gtfs-rt.mtd.org/trip-updates"
cheaders = {"accept": "application/protobuf"}

con = sqlite3.connect(DATA / "recorder.db")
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

while True:
    cur_time = int(time.time())
    try:
        response = requests.get(url=url, params=None, headers=cheaders, timeout=10)
        if response.status_code == 200:
            feed = gtfs_realtime_pb2.FeedMessage()
            buf = response.content
            feed.ParseFromString(response.content)

            for ent in feed.entity:
                for seq in ent.trip_update.stop_time_update:
                        cur.execute("INSERT OR REPLACE INTO buses (start_date, trip_id, route_id, stop_sequence, stop_id, arrival, departure, feed_timestamp, received_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", 
                            (ent.trip_update.trip.start_date, ent.trip_update.trip.trip_id, ent.trip_update.trip.route_id, seq.stop_sequence, seq.stop_id, seq.arrival.time, seq.departure.time, feed.header.timestamp, cur_time))
            con.commit()
            cur.execute("SELECT COUNT(*) FROM buses")
            print("Time and Count: " + str(time.time()) + " " + str(cur.fetchone()))
        else: 
            print("Error: " + str(response.status_code))     
    except requests.RequestException as e:
        print(e)
    except DecodeError as e:
        print(e)
    time.sleep(60)