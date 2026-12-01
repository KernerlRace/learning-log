"""Упражнения к уроку 02 (строки).    python course/02_exercises.py"""
from _check import run


def initials(full_name: str) -> str:
    """'Mykyta Paliienko' -> 'M.P.' Слова разделены пробелами (возможно, несколькими)."""
    raise NotImplementedError


def is_palindrome(s: str) -> bool:
    """Читается одинаково в обе стороны, без учёта регистра: 'Level' -> True, 'abc' -> False."""
    raise NotImplementedError


def count_vowels(s: str) -> int:
    """Сколько гласных a, e, i, o, u (любого регистра): 'Programming' -> 3."""
    raise NotImplementedError


def reverse_words(s: str) -> str:
    """Слова в обратном порядке, по одному пробелу между ними: '  the sky  is blue ' -> 'blue is sky the'."""
    raise NotImplementedError


def caesar(s: str, shift: int) -> str:
    """Сдвиг каждой строчной латинской буквы по алфавиту по кругу; остальные символы как есть.
    caesar('abz!', 1) -> 'bca!'. Подсказка: ord, chr и % 26."""
    raise NotImplementedError


if __name__ == "__main__":
    print("== initials")
    run([("two words", lambda: initials("Mykyta Paliienko"), "M.P."),
         ("extra spaces", lambda: initials("  ada   lovelace "), "A.L."),
         ("one word", lambda: initials("Plato"), "P.")])
    print("\n== is_palindrome")
    run([("Level", lambda: is_palindrome("Level"), True), ("abc", lambda: is_palindrome("abc"), False),
         ("empty", lambda: is_palindrome(""), True), ("one", lambda: is_palindrome("x"), True)])
    print("\n== count_vowels")
    run([("Programming", lambda: count_vowels("Programming"), 3), ("AEIOU", lambda: count_vowels("AEIOU"), 5),
         ("none", lambda: count_vowels("rhythm"), 0)])
    print("\n== reverse_words")
    run([("spaces", lambda: reverse_words("  the sky  is blue "), "blue is sky the"),
         ("one", lambda: reverse_words("hello"), "hello")])
    print("\n== caesar")
    run([("wrap", lambda: caesar("abz!", 1), "bca!"), ("zero", lambda: caesar("hello", 0), "hello"),
         ("full circle", lambda: caesar("hello", 26), "hello"), ("big", lambda: caesar("xyz", 3), "abc")])
