"""Poll the MBTA v3 API for live vehicle positions on Route 1 and persist them to MySQL."""
import json
import urllib.request

import mysqldb

MBTA_URL = "https://api-v3.mbta.com/vehicles?filter[route]=1&include=trip"
FIELDS = ["bearing", "current_status", "current_stop_sequence", "direction_id",
          "label", "occupancy_status", "speed", "updated_at"]


def call_mbta_api():
    with urllib.request.urlopen(MBTA_URL) as response:
        data = json.loads(response.read().decode())

    buses = []
    for bus in data["data"]:
        attrs = bus["attributes"]
        record = {"id": bus["id"], "longitude": attrs["longitude"], "latitude": attrs["latitude"]}
        record.update({field: attrs.get(field) for field in FIELDS})
        buses.append(record)

    mysqldb.insert_mbta_records(buses)
    return buses
