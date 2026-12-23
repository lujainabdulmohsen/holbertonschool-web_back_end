#!/usr/bin/env python3
"""Display statistics about Nginx logs stored in MongoDB."""
from pymongo import MongoClient


def log_stats():
    """Print log counts, HTTP methods and status checks."""
    client = MongoClient("mongodb://127.0.0.1:27017")
    collection = client.logs.nginx

    print("{} logs".format(collection.count_documents({})))
    print("Methods:")

    methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]

    for method in methods:
        count = collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))

    status = collection.count_documents({
        "method": "GET",
        "path": "/status"
    })
    print("{} status check".format(status))


if __name__ == "__main__":
    log_stats()
