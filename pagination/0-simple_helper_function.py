#!/usr/bin/env python3
"""Simple helper function for pagination."""

from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for a given page."""
    start = (page - 1) * page_size
    end = page * page_size
    return (start, end)
