#!/usr/bin/env python3
"""Display Nginx log statistics and the top 10 IP addresses."""
from pymongo import MongoClient


def log_stats():
    """Print log statistics and the most frequent IP addresses."""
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

    print("IPs:")

    top_ips = collection.aggregate([
        {"$group": {"_id": "$ip", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ])

    for ip in top_ips:
        print("\t{}: {}".format(ip["_id"], ip["count"]))


if __name__ == "__main__":
    log_stats()
