"""Every 10 s: pull MBTA positions into MySQL. Serves a live Mapbox map on :3000."""
import json
import os
import time
from threading import Timer

from flask import Flask, render_template

import MBTAApiClient

POLL_SECONDS = 10
buses = []


def update_data():
    global buses
    buses = MBTAApiClient.call_mbta_api()


def timeloop():
    print(f"--- {time.ctime()} --- {len(buses)} buses")
    update_data()
    Timer(POLL_SECONDS, timeloop).start()


app = Flask(__name__)


@app.route("/")
def root():
    return render_template("index.html", mapbox_token=os.environ.get("MAPBOX_TOKEN", ""))


@app.route("/location")
def location():
    return json.dumps(buses, default=str)


if __name__ == "__main__":
    timeloop()
    app.run(port=3000)
