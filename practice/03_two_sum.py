"""Two Sum (easy)

A list of integers `nums` and an integer `target`. Exactly one pair of different positions i and j has
nums[i] + nums[j] == target. Return those two positions [i, j], in any order. A position cannot be used twice.

    nums=[2, 7, 11, 15], target=9  -> [0, 1]    (2 + 7)
    nums=[3, 2, 4],      target=6  -> [1, 2]    (2 + 4, not 3 + 3: position 0 cannot be used twice)

Brute force first: what is it, and what is its Big-O? Then: what question does the brute force keep asking
again and again, and which structure from week 1 answers it fast?

Run:  python practice/03_two_sum.py
"""
from _check import run


def two_sum(nums: list[int], target: int) -> list[int]:
    raise NotImplementedError


if __name__ == "__main__":
    big = list(range(1, 20_001))
    run([
        ("example 1", lambda: two_sum([2, 7, 11, 15], 9), [0, 1]),
        ("example 2: no reusing a position", lambda: two_sum([3, 2, 4], 6), [1, 2]),
        ("equal values", lambda: two_sum([3, 3], 6), [0, 1]),
        ("negatives", lambda: two_sum([-3, 4, 3, 90], 0), [0, 2]),
        ("pair at the end (must be fast)", lambda: two_sum(big, 39_999), [19_998, 19_999]),
    ], same=lambda got, want: sorted(got) == sorted(want))
