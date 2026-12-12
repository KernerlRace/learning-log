"""Упражнения к уроку 09 (два указателя, скользящее окно).    python course/09_exercises.py"""
from _check import run


def is_clean_palindrome(s: str) -> bool:
    """Палиндром, если смотреть только на буквы и цифры, без учёта регистра:
    "A man, a plan, a canal: Panama" -> True. Два указателя, пропускай символы, где not ch.isalnum()."""
    raise NotImplementedError


def two_sum_sorted(nums: list[int], target: int) -> list[int]:
    """nums отсортирован. Индексы [i, j], i < j, с суммой target; ответ ровно один. Два указателя, O(1) памяти."""
    raise NotImplementedError


def reverse_in_place(chars: list[str]) -> list[str]:
    """Развернуть список на месте обменами (без [::-1] и reversed) и вернуть его же."""
    raise NotImplementedError


def move_zeros(nums: list[int]) -> list[int]:
    """Все нули в конец, порядок остальных сохранить, на месте; вернуть тот же список.
    [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]. Быстрый и медленный указатели."""
    raise NotImplementedError


def max_sum_k(nums: list[int], k: int) -> int:
    """Наибольшая сумма подряд идущих k элементов, окно за O(n). 1 <= k <= len(nums)."""
    raise NotImplementedError


def longest_no_repeat(s: str) -> int:
    """Длина самой длинной подстроки без повторяющихся символов: "abcabcbb" -> 3, "pwwkew" -> 3."""
    raise NotImplementedError


def min_window_sum_at_least(nums: list[int], target: int) -> int:
    """Длина самого короткого подмассива подряд с суммой >= target, или 0. Числа положительные.
    ([2, 3, 1, 2, 4, 3], 7) -> 2, это [4, 3]. Окно переменного размера: сжимай, пока сумма >= target."""
    raise NotImplementedError


if __name__ == "__main__":
    big = list(range(1, 10_001))
    print("== is_clean_palindrome")
    run([("panama", lambda: is_clean_palindrome("A man, a plan, a canal: Panama"), True),
         ("race", lambda: is_clean_palindrome("race a car"), False), ("blank", lambda: is_clean_palindrome(" ,."), True)])
    print("\n== two_sum_sorted")
    run([("example", lambda: two_sum_sorted([2, 7, 11, 15], 9), [0, 1]), ("ends", lambda: two_sum_sorted([1, 3, 4, 6], 7), [0, 3]),
         ("big", lambda: two_sum_sorted(big, 19_999), [9_998, 9_999])])
    print("\n== reverse_in_place")
    run([("odd", lambda: reverse_in_place(list("abc")), ["c", "b", "a"]), ("even", lambda: reverse_in_place(list("ab")), ["b", "a"]),
         ("empty", lambda: reverse_in_place([]), [])])
    print("\n== move_zeros")
    run([("example", lambda: move_zeros([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0]), ("none", lambda: move_zeros([1, 2]), [1, 2]),
         ("all", lambda: move_zeros([0, 0]), [0, 0])])
    print("\n== max_sum_k")
    run([("example", lambda: max_sum_k([2, 1, 5, 1, 3, 2], 3), 9), ("k=1", lambda: max_sum_k([-1, -7, -2], 1), -1),
         ("big", lambda: max_sum_k(big, 1000), sum(range(9_001, 10_001)))])
    print("\n== longest_no_repeat")
    run([("abcabcbb", lambda: longest_no_repeat("abcabcbb"), 3), ("bbbbb", lambda: longest_no_repeat("bbbbb"), 1),
         ("pwwkew", lambda: longest_no_repeat("pwwkew"), 3), ("empty", lambda: longest_no_repeat(""), 0),
         ("abba", lambda: longest_no_repeat("abba"), 2)])
    print("\n== min_window_sum_at_least")
    run([("example", lambda: min_window_sum_at_least([2, 3, 1, 2, 4, 3], 7), 2),
         ("one", lambda: min_window_sum_at_least([1, 4, 4], 4), 1), ("none", lambda: min_window_sum_at_least([1, 1, 1], 11), 0)])
