import distance_calculator as d
from functools import cmp_to_key
import sqlite3
from pathlib import Path

DATA = Path(__file__).parent.parent / "model" / "data"


def compare_dist(a, b):
    if a["distance"] != b["distance"]:
        return -1 if a["distance"] < b["distance"] else 1

    if a["name"] != b["name"]:
        return -1 if a["name"] < b["name"] else 1

    return 0

def closest_stops(lat, lon, stops=10):
    with sqlite3.connect(DATA / "recorder.db") as conn:
        cur = conn.cursor()
    cur.execute("SELECT stop_lat, stop_lon, stop_name, merged_id FROM merged_stops")
    rows = cur.fetchall()

    l = []

    for row in rows:
        dist = d.dist(lat, lon, row[0], row[1])
        l.append({"id": row[3], "name": row[2], "distance": dist})

    sorted_l = sorted(l, key=cmp_to_key(compare_dist))

    return sorted_l[:stops]


