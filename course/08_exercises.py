"""Упражнения к уроку 08 (кортежи, enumerate, zip, сортировка).    python course/08_exercises.py"""
from _check import run


def min_max(nums: list[int]) -> tuple[int, int]:
    """(минимум, максимум) за один проход, без min() и max(). Список не пустой."""
    raise NotImplementedError


def pair_up(names: list[str], scores: list[int]) -> dict[str, int]:
    """Словарь имя -> балл через zip: (["ann", "bob"], [90, 75]) -> {"ann": 90, "bob": 75}."""
    raise NotImplementedError


def indices_of(nums: list[int], target: int) -> list[int]:
    """Все индексы, где стоит target, через enumerate: ([1, 2, 1], 1) -> [0, 2]."""
    raise NotImplementedError


def sort_by_length_then_alpha(words: list[str]) -> list[str]:
    """Сначала короткие, при равной длине — по алфавиту: ["bb", "a", "ab", "c"] -> ["a", "c", "ab", "bb"]."""
    raise NotImplementedError


def top_students(people: list[tuple[str, int]], k: int) -> list[str]:
    """Имена k лучших по баллу, по убыванию; при равенстве — по алфавиту.
    ([("bob", 75), ("cat", 90), ("ann", 90)], 2) -> ["ann", "cat"]."""
    raise NotImplementedError


def is_sorted(nums: list[int]) -> bool:
    """Отсортирован ли список по неубыванию. Соседние пары через zip(nums, nums[1:])."""
    raise NotImplementedError


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Слить пересекающиеся интервалы: [[1, 3], [8, 10], [2, 6]] -> [[1, 6], [8, 10]].
    [1, 4] и [4, 5] касаются — сливаются в [1, 5]. Отсортируй по началу, потом один проход.
    Это задача Merge Intervals — очень частая на собеседованиях."""
    raise NotImplementedError


if __name__ == "__main__":
    print("== min_max")
    run([("example", lambda: min_max([3, 1, 4, 1, 5]), (1, 5)), ("one", lambda: min_max([7]), (7, 7)),
         ("negatives", lambda: min_max([-2, -9, 0]), (-9, 0))])
    print("\n== pair_up")
    run([("example", lambda: pair_up(["ann", "bob"], [90, 75]), {"ann": 90, "bob": 75}), ("empty", lambda: pair_up([], []), {})])
    print("\n== indices_of")
    run([("example", lambda: indices_of([1, 2, 1], 1), [0, 2]), ("none", lambda: indices_of([1, 2], 9), [])])
    print("\n== sort_by_length_then_alpha")
    run([("example", lambda: sort_by_length_then_alpha(["bb", "a", "ab", "c"]), ["a", "c", "ab", "bb"]),
         ("empty", lambda: sort_by_length_then_alpha([]), [])])
    print("\n== top_students")
    run([("tie", lambda: top_students([("bob", 75), ("cat", 90), ("ann", 90)], 2), ["ann", "cat"]),
         ("all", lambda: top_students([("x", 1), ("y", 2)], 5), ["y", "x"])])
    print("\n== is_sorted")
    run([("yes", lambda: is_sorted([1, 2, 2, 5]), True), ("no", lambda: is_sorted([1, 3, 2]), False),
         ("empty", lambda: is_sorted([]), True)])
    print("\n== merge_intervals")
    run([("example", lambda: merge_intervals([[1, 3], [8, 10], [2, 6]]), [[1, 6], [8, 10]]),
         ("touch", lambda: merge_intervals([[1, 4], [4, 5]]), [[1, 5]]),
         ("inside", lambda: merge_intervals([[1, 10], [2, 3]]), [[1, 10]]),
         ("empty", lambda: merge_intervals([]), [])])
