"""Упражнения к уроку 07 (словари и множества).    python course/07_exercises.py"""
from _check import run


def char_frequency(text: str) -> dict[str, int]:
    """Сколько раз встречается каждый символ: "aab" -> {"a": 2, "b": 1}. Руками через .get, без Counter."""
    raise NotImplementedError


def first_unique_char(text: str) -> int:
    """Индекс первого символа, который встречается ровно один раз, или -1: "leetcode" -> 0, "loveleetcode" -> 2.
    Два прохода: сначала посчитать, потом найти."""
    raise NotImplementedError


def word_count(sentence: str) -> dict[str, int]:
    """Частота слов без учёта регистра, слова разделены пробелами: "The cat the" -> {"the": 2, "cat": 1}."""
    raise NotImplementedError


def common_elements(a: list[int], b: list[int]) -> list[int]:
    """Числа, которые есть в обоих списках, без повторов, по возрастанию: ([1, 2, 2, 3], [2, 3, 4]) -> [2, 3]."""
    raise NotImplementedError


def has_pair_with_sum(nums: list[int], target: int) -> bool:
    """Есть ли два РАЗНЫХ элемента (по позиции) с суммой target. Один проход с множеством, O(n)."""
    raise NotImplementedError


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    """Сгруппировать слова по длине, внутри группы — в исходном порядке: ["ab", "c", "de"] -> {2: ["ab", "de"], 1: ["c"]}."""
    raise NotImplementedError


def invert(d: dict[str, int]) -> dict[int, list[str]]:
    """Перевернуть словарь: значение -> список ключей с этим значением, в исходном порядке.
    {"a": 1, "b": 2, "c": 1} -> {1: ["a", "c"], 2: ["b"]}."""
    raise NotImplementedError


if __name__ == "__main__":
    print("== char_frequency")
    run([("aab", lambda: char_frequency("aab"), {"a": 2, "b": 1}), ("empty", lambda: char_frequency(""), {})])
    print("\n== first_unique_char")
    run([("leetcode", lambda: first_unique_char("leetcode"), 0), ("love", lambda: first_unique_char("loveleetcode"), 2),
         ("none", lambda: first_unique_char("aabb"), -1), ("empty", lambda: first_unique_char(""), -1)])
    print("\n== word_count")
    run([("the cat", lambda: word_count("The cat the"), {"the": 2, "cat": 1}), ("one", lambda: word_count("hi"), {"hi": 1})])
    print("\n== common_elements")
    run([("example", lambda: common_elements([1, 2, 2, 3], [2, 3, 4]), [2, 3]),
         ("none", lambda: common_elements([1], [2]), []), ("order", lambda: common_elements([9, 5, 1], [1, 9]), [1, 9])])
    print("\n== has_pair_with_sum")
    big = list(range(10_000))
    run([("yes", lambda: has_pair_with_sum([2, 7, 11, 15], 9), True), ("no", lambda: has_pair_with_sum([1, 2, 3], 7), False),
         ("not itself", lambda: has_pair_with_sum([5], 10), False), ("twice", lambda: has_pair_with_sum([5, 5], 10), True),
         ("big", lambda: has_pair_with_sum(big, -1), False)])
    print("\n== group_by_length")
    run([("example", lambda: group_by_length(["ab", "c", "de"]), {2: ["ab", "de"], 1: ["c"]}),
         ("empty", lambda: group_by_length([]), {})])
    print("\n== invert")
    run([("example", lambda: invert({"a": 1, "b": 2, "c": 1}), {1: ["a", "c"], 2: ["b"]}), ("empty", lambda: invert({}), {})])
