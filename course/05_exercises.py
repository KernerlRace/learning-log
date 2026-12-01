"""Упражнения к уроку 05 (списки).    python course/05_exercises.py"""
from _check import run


def second_largest(nums: list[int]) -> int:
    """Второе по величине РАЗНОЕ значение: [3, 5, 5, 1] -> 3. В списке минимум два разных значения.
    Попробуй за один проход, без сортировки."""
    raise NotImplementedError


def remove_duplicates_keep_order(nums: list[int]) -> list[int]:
    """Убрать повторы, сохранив порядок первых появлений: [3, 1, 3, 2, 1] -> [3, 1, 2]."""
    raise NotImplementedError


def running_sum(nums: list[int]) -> list[int]:
    """Накопленные суммы: [1, 2, 3, 4] -> [1, 3, 6, 10]."""
    raise NotImplementedError


def rotate_right(nums: list[int], k: int) -> list[int]:
    """Сдвиг вправо на k по кругу, новый список: ([1, 2, 3, 4, 5], 2) -> [4, 5, 1, 2, 3]. k может быть > длины."""
    raise NotImplementedError


def transpose(grid: list[list[int]]) -> list[list[int]]:
    """Строки становятся столбцами: [[1, 2, 3], [4, 5, 6]] -> [[1, 4], [2, 5], [3, 6]]."""
    raise NotImplementedError


def squares_of_evens(nums: list[int]) -> list[int]:
    """Квадраты только чётных чисел, одним генератором списка: [1, 2, 3, 4] -> [4, 16]."""
    raise NotImplementedError


if __name__ == "__main__":
    print("== second_largest")
    run([("dups", lambda: second_largest([3, 5, 5, 1]), 3), ("two", lambda: second_largest([2, 1]), 1),
         ("negatives", lambda: second_largest([-1, -5, -3]), -3)])
    print("\n== remove_duplicates_keep_order")
    run([("example", lambda: remove_duplicates_keep_order([3, 1, 3, 2, 1]), [3, 1, 2]),
         ("empty", lambda: remove_duplicates_keep_order([]), [])])
    print("\n== running_sum")
    run([("example", lambda: running_sum([1, 2, 3, 4]), [1, 3, 6, 10]), ("empty", lambda: running_sum([]), [])])
    print("\n== rotate_right")
    run([("2", lambda: rotate_right([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3]),
         ("k > len", lambda: rotate_right([1, 2, 3], 4), [3, 1, 2]), ("0", lambda: rotate_right([1, 2], 0), [1, 2]),
         ("empty", lambda: rotate_right([], 3), [])])
    print("\n== transpose")
    run([("2x3", lambda: transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]]),
         ("1x1", lambda: transpose([[7]]), [[7]])])
    print("\n== squares_of_evens")
    run([("example", lambda: squares_of_evens([1, 2, 3, 4]), [4, 16]), ("none", lambda: squares_of_evens([1, 3]), [])])
