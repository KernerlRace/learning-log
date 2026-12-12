"""Упражнения к уроку 14 (бинарный поиск).    python course/14_exercises.py   Без bisect: руками."""
from _check import run


def search(nums: list[int], target: int) -> int:
    """Индекс target в отсортированном списке без повторов, или -1. O(log n)."""
    raise NotImplementedError


def search_insert(nums: list[int], target: int) -> int:
    """Позиция, куда вставить target, чтобы список остался отсортированным (если есть — его индекс).
    ([1, 3, 5, 6], 5) -> 2, ([1, 3, 5, 6], 2) -> 1, ([1, 3, 5, 6], 7) -> 4."""
    raise NotImplementedError


def first_and_last(nums: list[int], target: int) -> list[int]:
    """Первый и последний индекс target в отсортированном списке с повторами, или [-1, -1].
    ([5, 7, 7, 8, 8, 10], 8) -> [3, 4]. Два бинарных поиска."""
    raise NotImplementedError


def int_sqrt(x: int) -> int:
    """Целая часть корня из x >= 0 без ** и math: 8 -> 2, 16 -> 4. Ищи наибольшее m, где m * m <= x."""
    raise NotImplementedError


def find_min_rotated(nums: list[int]) -> int:
    """Отсортированный список без повторов «повернули»: [3, 4, 5, 1, 2]. Найти минимум за O(log n).
    Сравнивай nums[mid] с nums[hi]: если больше — минимум правее mid."""
    raise NotImplementedError


def min_eating_speed(piles: list[int], hours: int) -> int:
    """Есть кучки бананов; за час можно съесть до k бананов из ОДНОЙ кучки. Минимальное k, чтобы успеть за hours часов.
    ([3, 6, 7, 11], 8) -> 4. Часов на кучку p при скорости k: (p + k - 1) // k. Поиск по ответу k в [1, max(piles)]."""
    raise NotImplementedError


if __name__ == "__main__":
    big = list(range(0, 400_000, 2))
    print("== search")
    run([("found", lambda: search([-1, 0, 3, 5, 9, 12], 9), 4), ("missing", lambda: search([-1, 0, 3, 5, 9, 12], 2), -1),
         ("one", lambda: search([5], 5), 0), ("empty", lambda: search([], 1), -1),
         ("big x1000", lambda: [search(big, 2 * i) for i in range(0, 200_000, 200)] == list(range(0, 200_000, 200)), True)])
    print("\n== search_insert")
    run([("found", lambda: search_insert([1, 3, 5, 6], 5), 2), ("middle", lambda: search_insert([1, 3, 5, 6], 2), 1),
         ("end", lambda: search_insert([1, 3, 5, 6], 7), 4), ("start", lambda: search_insert([1, 3, 5, 6], 0), 0),
         ("empty", lambda: search_insert([], 3), 0)])
    print("\n== first_and_last")
    many = [7] * 200_000
    run([("example", lambda: first_and_last([5, 7, 7, 8, 8, 10], 8), [3, 4]),
         ("missing", lambda: first_and_last([5, 7, 7, 8, 8, 10], 6), [-1, -1]), ("empty", lambda: first_and_last([], 0), [-1, -1]),
         ("all same x100", lambda: [first_and_last(many, 7) for _ in range(100)][-1], [0, 199_999])])
    print("\n== int_sqrt")
    run([("8", lambda: int_sqrt(8), 2), ("16", lambda: int_sqrt(16), 4), ("0", lambda: int_sqrt(0), 0), ("1", lambda: int_sqrt(1), 1),
         ("huge", lambda: int_sqrt(10 ** 14 + 5), 10 ** 7)])
    print("\n== find_min_rotated")
    run([("rotated", lambda: find_min_rotated([3, 4, 5, 1, 2]), 1), ("more", lambda: find_min_rotated([4, 5, 6, 7, 0, 1, 2]), 0),
         ("not rotated", lambda: find_min_rotated([1, 2, 3]), 1), ("one", lambda: find_min_rotated([9]), 9),
         ("two", lambda: find_min_rotated([2, 1]), 1)])
    print("\n== min_eating_speed")
    run([("example", lambda: min_eating_speed([3, 6, 7, 11], 8), 4), ("tight", lambda: min_eating_speed([30, 11, 23, 4, 20], 5), 30),
         ("loose", lambda: min_eating_speed([30, 11, 23, 4, 20], 6), 23),
         ("huge pile", lambda: min_eating_speed([20_000_000], 2), 10_000_000)])
