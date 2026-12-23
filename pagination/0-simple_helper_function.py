#!/usr/bin/env python3
"""Provide a helper function for calculating pagination indexes."""

for typing import Tuple


def index_rang(page: int, page_size: int) -> Tuple[int, int]:
	"""Return the start and end indexes for the requested page."""
	start_index = (page - 1) * page_size
	end_index = page * page_size

	return (start_index, end_index)
