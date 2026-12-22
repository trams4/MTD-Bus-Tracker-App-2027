import requests
from google.transit import gtfs_realtime_pb2

url = "https://gtfs-rt.mtd.org/trip-updates"
cheaders = {"accept": "application/protobuf"}

# GET req
response = requests.get(url=url, params=None, headers=cheaders, timeout=10)
response.raise_for_status()

# If it worked

# Write
buf = response.content
with open("feed.pb", mode="wb") as file:
    file.write(buf)

# Read
feed = gtfs_realtime_pb2.FeedMessage()
with open("feed.pb", mode="rb") as file:
    feedpbr = file.read()
feed.ParseFromString(feedpbr)

# Print
print(feed.header.timestamp)
print(len(feed.entity))




    