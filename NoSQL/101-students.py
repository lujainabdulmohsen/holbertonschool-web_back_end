#!/usr/bin/env python3
"""Return students sorted by their average score."""


def top_students(mongo_collection):
    """Return all students ordered by average score descending."""
    return list(mongo_collection.aggregate([
        {"$addFields": {"averageScore": {"$avg": "$topics.score"}}},
        {"$sort": {"averageScore": -1}}
    ]))
