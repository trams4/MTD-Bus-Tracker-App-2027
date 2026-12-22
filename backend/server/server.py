import os
import requests
import json

url = "https://api.mtd.dev/stops/IU/departures"
custom_headers = {"accept": "application/json", 
                  "X-ApiKey": os.environ["API_KEY"]
                  }

response = requests.get(url=url, params=None, headers=custom_headers, timeout=10)

print(response.status_code)

json_rep = response.json()

print(len(os.environ["API_KEY"]) != 0)


for item in json_rep['result']:
    print(item["headsign"])




