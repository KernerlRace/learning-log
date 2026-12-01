"""Top K Frequent Elements (medium)

A list of integers and a number k. Return the k values that appear most often, in any order. The answer is
guaranteed to be unique (no ties at the cut).

    nums=[1, 1, 1, 2, 2, 3], k=2  -> [1, 2]
    nums=[1], k=1                 -> [1]

Two steps, solve each in words first: (1) how many times does each value appear? (2) given those counts, how do
you pick the k largest? Sorting works: what is its Big-O? Can you beat it? (Hint words to look up if stuck:
"bucket sort", "heap". Look them up only after a real attempt.)

Run:  python practice/05_top_k_frequent.py
"""
from _check import run


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    raise NotImplementedError


if __name__ == "__main__":
    run([
        ("example 1", lambda: top_k_frequent([1, 1, 1, 2, 2, 3], 2), [1, 2]),
        ("example 2", lambda: top_k_frequent([1], 1), [1]),
        ("negatives", lambda: top_k_frequent([-1, -1, 4, 4, 4, 7], 2), [4, -1]),
        ("k equals the number of values", lambda: top_k_frequent([5, 6, 6], 2), [5, 6]),
        ("big (must be fast)", lambda: top_k_frequent([i % 1000 for i in range(200_000)] + [7] * 50, 1), [7]),
    ], same=lambda got, want: sorted(got) == sorted(want))
