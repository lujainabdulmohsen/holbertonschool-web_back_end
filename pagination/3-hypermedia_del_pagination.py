#!/usr/bin/env python3
"""Implement deletion-resilient hypermedia pagination."""

import csv
import math
from typing import List, Dict


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the dataset and indexed dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Load and return the cached dataset without its header."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset indexed by sorting position."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            truncated_dataset = dataset[:1000]
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None,
                        page_size: int = 10) -> Dict:
        """Return a page without missing items after deletions."""
        dataset = self.indexed_dataset()

        assert index is not None
        assert 0 <= index < len(self.dataset())

        indexes = sorted(key for key in dataset if key >= index)
        selected = indexes[:page_size]
        data = [dataset[key] for key in selected]

        return {
            "index": index,
            "data": data,
            "page_size": page_size,
            "next_index": selected[-1] + 1 if selected else index
        }
