"""Упражнения к уроку 03 (условия).    python course/03_exercises.py"""
from _check import run


def sign(n: int) -> str:
    """'positive', 'negative' или 'zero'."""
    raise NotImplementedError


def grade(score: int) -> str:
    """90 и выше -> 'A', 80–89 -> 'B', 70–79 -> 'C', ниже 70 -> 'F'."""
    raise NotImplementedError


def is_leap_year(year: int) -> bool:
    """Високосный: делится на 4, но не на 100 — или делится на 400. 2000 -> True, 1900 -> False, 2024 -> True."""
    raise NotImplementedError


def fizzbuzz_word(n: int) -> str:
    """Делится на 3 и на 5 -> 'FizzBuzz', только на 3 -> 'Fizz', только на 5 -> 'Buzz', иначе само число строкой."""
    raise NotImplementedError


def max_of_three(a: int, b: int, c: int) -> int:
    """Наибольшее из трёх — только через if, без max()."""
    raise NotImplementedError


if __name__ == "__main__":
    print("== sign")
    run([("5", lambda: sign(5), "positive"), ("-3", lambda: sign(-3), "negative"), ("0", lambda: sign(0), "zero")])
    print("\n== grade")
    run([(str(s), (lambda s=s: grade(s)), g)
         for s, g in [(95, "A"), (90, "A"), (89, "B"), (70, "C"), (69, "F"), (0, "F")]])
    print("\n== is_leap_year")
    run([(str(y), (lambda y=y: is_leap_year(y)), v)
         for y, v in [(2000, True), (1900, False), (2024, True), (2023, False)]])
    print("\n== fizzbuzz_word")
    run([(str(n), (lambda n=n: fizzbuzz_word(n)), w)
         for n, w in [(15, "FizzBuzz"), (9, "Fizz"), (10, "Buzz"), (7, "7")]])
    print("\n== max_of_three")
    run([("first", lambda: max_of_three(9, 2, 3), 9), ("middle", lambda: max_of_three(1, 9, 3), 9),
         ("last", lambda: max_of_three(1, 2, 9), 9), ("ties", lambda: max_of_three(5, 5, 1), 5)])
