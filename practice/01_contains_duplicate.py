"""Contains Duplicate (easy) · REVIEW: solved once on 2026-11-15. Rewrite it from an empty function, without
opening problems/contains-duplicate.md.

Given a list of integers, return True if some value appears at least twice, otherwise False.

    [1, 2, 3, 1]  -> True
    [1, 2, 3, 4]  -> False

Run:  python practice/01_contains_duplicate.py
"""
from _check import run


def contains_duplicate(nums: list[int]) -> bool:
    raise NotImplementedError


if __name__ == "__main__":
    run([
        ("example 1", lambda: contains_duplicate([1, 2, 3, 1]), True),
        ("example 2", lambda: contains_duplicate([1, 2, 3, 4]), False),
        ("empty list", lambda: contains_duplicate([]), False),
        ("one element", lambda: contains_duplicate([7]), False),
        ("all equal", lambda: contains_duplicate([5, 5, 5]), True),
        ("negatives", lambda: contains_duplicate([-1, 0, 1, -1]), True),
        ("duplicate at the very end", lambda: contains_duplicate(list(range(20_000)) + [19_999]), True),
        ("big, no duplicates (must be fast)", lambda: contains_duplicate(list(range(20_000))), False),
    ])
