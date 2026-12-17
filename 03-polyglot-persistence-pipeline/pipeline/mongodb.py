"""MongoDB: document replica of the latest MySQL rows (idempotent upserts)."""
import pymongo
from pymongo import MongoClient

from config import MONGO_URI

posts = MongoClient(MONGO_URI).pluto.posts


def write(stamps):
    for stamp in stamps:
        item = {"stamp": stamp}
        posts.update_one(item, {"$set": item}, upsert=True)


def read(limit=5):
    return [p["stamp"] for p in posts.find().sort("stamp", pymongo.DESCENDING).limit(limit)]


def delete():
    posts.delete_many({})
