"""MySQL: system of record. Every loop writes one new timestamped row."""
import atexit
import uuid
from datetime import datetime

import pymysql

from config import MYSQL

cnx = pymysql.connect(**MYSQL)
cursor = cnx.cursor()


def write():
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO posts (id, stamp) VALUES (%s, %s)", (str(uuid.uuid4()), stamp))
    cnx.commit()


def read(limit=5):
    """Return the most recent `limit` timestamps."""
    cursor.execute("SELECT stamp FROM posts ORDER BY stamp DESC LIMIT %s", (limit,))
    return [row[0] for row in cursor.fetchall()]


def delete():
    cursor.execute("TRUNCATE posts")
    cnx.commit()


@atexit.register
def _close():
    cursor.close()
    cnx.close()
