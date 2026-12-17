"""Every 5 seconds: write to MySQL, then propagate the latest data to
MongoDB, Redis and Cassandra, and verify each store.

    python scheduler.py          # run the loop (Ctrl+C to stop)
    python scheduler.py -clear   # wipe data in all four stores
"""
import sys
import time
from threading import Timer

import cassandradb
import mongodb
import mysqldb
import redisdb

INTERVAL_SECONDS = 5


def clear_all():
    for db in (mysqldb, mongodb, redisdb, cassandradb):
        db.delete()
    print("Deleted data in all databases.")


def show(stamps, name):
    print(f"Data in {name}:")
    for stamp in stamps:
        print(f"  {stamp}")


def loop():
    print(f"--- LOOP: {time.ctime()} ---")
    mysqldb.write()
    latest = mysqldb.read()
    show(latest, "MySQL")

    mongodb.write(latest)
    redisdb.write(latest)
    cassandradb.write(latest)

    show(mongodb.read(), "MongoDB")
    print(f"Redis     LastInsertDate = {redisdb.read()}")
    print(f"Cassandra maxTimeStamp   = {cassandradb.read()}")

    Timer(INTERVAL_SECONDS, loop).start()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "-clear":
        clear_all()
        sys.exit()
    loop()
