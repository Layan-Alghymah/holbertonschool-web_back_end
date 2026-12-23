#!/usr/bin/env python3
"""Implement deletion-resilient hypermedia pagination."""

import csv
from typing import List, Dict


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Read and cache the dataset without its header."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset with stable indexes."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None,
                        page_size: int = 10) -> Dict:
        """Return a page while skipping deleted records."""
        dataset = self.indexed_dataset()
        total = len(self.dataset())

        if index is None:
            index = 0

        assert type(index) is int and 0 <= index < total
        assert type(page_size) is int and page_size > 0

        data = []
        current = index

        while len(data) < page_size and current < total:
            if current in dataset:
                data.append(dataset[current])
            current += 1

        while current < total and current not in dataset:
            current += 1

        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": current if current < total else None
        }
