"""Redis: key-value cache holding the last insert timestamp."""
import redis

from config import REDIS_HOST, REDIS_PORT

client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0)


def write(stamps):
    client.set("LastInsertDate", str(stamps[0]))


def read():
    value = client.get("LastInsertDate")
    return value.decode("utf-8") if value else None


def delete():
    client.delete("LastInsertDate")
