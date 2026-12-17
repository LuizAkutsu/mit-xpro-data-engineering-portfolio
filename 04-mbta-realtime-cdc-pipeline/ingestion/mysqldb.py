"""MySQL sink for MBTA vehicle snapshots."""
import os

import mysql.connector

INSERT_SQL = """
    INSERT INTO mbta_buses
        (id, longitude, latitude, bearing, current_status, current_stop_sequence,
         direction_id, label, occupancy_status, speed, updated_at)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
"""


def insert_mbta_records(buses):
    cnx = mysql.connector.connect(
        host=os.environ.get("MYSQL_HOST", "localhost"),
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=os.environ.get("MYSQL_USER", "root"),
        password=os.environ.get("MYSQL_PASSWORD", ""),
        database=os.environ.get("MYSQL_DB", "MBTAdb"),
    )
    cursor = cnx.cursor()
    cursor.executemany(INSERT_SQL, [
        (b["id"], b["longitude"], b["latitude"], b["bearing"], b["current_status"],
         b["current_stop_sequence"], b["direction_id"], b["label"],
         b["occupancy_status"], b["speed"])
        for b in buses
    ])
    cnx.commit()
    cursor.close()
    cnx.close()
