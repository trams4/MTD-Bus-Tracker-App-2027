import os
import requests

url = "https://api.mtd.dev/stops/IU/departures"
custom_headers = {"accept": "application/json", 
                  "X-ApiKey": os.environ["API_KEY"]
                  }

response = requests.get(url=url, params=None, headers=custom_headers, timeout=10)

# Read
print(response.status_code)

# Check if API_KEY worked too
print(len(os.environ["API_KEY"]) != 0)

# Get text
if response.status_code == 200:
    json_rep = response.json()
    # The reply
    print(json_rep)
    for item in json_rep['result']:
        print("Route: " + item["headsign"])
        print("Scheduled Time: " + item["scheduledDeparture"])
        print("Estimated Time: " + item["estimatedDeparture"])






