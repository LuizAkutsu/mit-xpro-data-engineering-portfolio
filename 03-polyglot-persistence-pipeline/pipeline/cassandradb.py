"""Cassandra: wide-column store keeping the max timestamp seen so far."""
from cassandra.cluster import Cluster

from config import CASSANDRA_HOSTS, CASSANDRA_PORT

session = Cluster(CASSANDRA_HOSTS, port=CASSANDRA_PORT).connect("stamps")


def write(stamps):
    session.execute(
        "UPDATE posts SET stamp = %s WHERE id = 'maxTimeStamp' IF EXISTS", (str(stamps[0]),)
    )


def read():
    row = session.execute("SELECT stamp FROM posts WHERE id = 'maxTimeStamp'").one()
    return row.stamp if row else None


def delete():
    session.execute("UPDATE posts SET stamp = '' WHERE id = 'maxTimeStamp'")
