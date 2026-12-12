"""Упражнения к уроку 06 (функции).    python course/06_exercises.py"""
from _check import run


def is_prime(n: int) -> bool:
    """Простое ли число: делится только на 1 и на себя. 0 и 1 — не простые.
    Достаточно проверять делители до корня из n: пока d * d <= n."""
    raise NotImplementedError


def count_vowels(text: str) -> int:
    """Сколько гласных (a, e, i, o, u) в строке, без учёта регистра: "Hello World" -> 3."""
    raise NotImplementedError


def clamp(x: int, low: int = 0, high: int = 100) -> int:
    """Зажать x в границы [low, high]: clamp(150) -> 100, clamp(-5) -> 0, clamp(5, 10, 20) -> 10."""
    raise NotImplementedError


def max_of_three(a: int, b: int, c: int) -> int:
    """Наибольшее из трёх, без max(). Только if."""
    raise NotImplementedError


def fizzbuzz(n: int) -> list[str]:
    """Список строк для 1..n: кратные 3 -> "Fizz", кратные 5 -> "Buzz", кратные обоим -> "FizzBuzz",
    остальные -> само число строкой. fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]."""
    raise NotImplementedError


def gcd(a: int, b: int) -> int:
    """Наибольший общий делитель по Евклиду: пока b не 0, (a, b) = (b, a % b). gcd(12, 18) -> 6."""
    raise NotImplementedError


def apply_n_times(f, x: int, n: int) -> int:
    """Применить функцию f к x n раз: apply_n_times(double, 1, 3) -> 8. Функция — тоже значение."""
    raise NotImplementedError


def double(x: int) -> int:
    return x * 2


if __name__ == "__main__":
    print("== is_prime")
    run([("0", lambda: is_prime(0), False), ("1", lambda: is_prime(1), False), ("2", lambda: is_prime(2), True),
         ("9", lambda: is_prime(9), False), ("97", lambda: is_prime(97), True), ("49", lambda: is_prime(49), False)])
    print("\n== count_vowels")
    run([("hello", lambda: count_vowels("Hello World"), 3), ("empty", lambda: count_vowels(""), 0),
         ("caps", lambda: count_vowels("AEIOU xyz"), 5)])
    print("\n== clamp")
    run([("high", lambda: clamp(150), 100), ("low", lambda: clamp(-5), 0), ("inside", lambda: clamp(42), 42),
         ("custom", lambda: clamp(5, 10, 20), 10)])
    print("\n== max_of_three")
    run([("first", lambda: max_of_three(9, 2, 3), 9), ("middle", lambda: max_of_three(1, 7, 3), 7),
         ("last", lambda: max_of_three(1, 2, 8), 8), ("equal", lambda: max_of_three(4, 4, 4), 4)])
    print("\n== fizzbuzz")
    run([("5", lambda: fizzbuzz(5), ["1", "2", "Fizz", "4", "Buzz"]), ("15th", lambda: fizzbuzz(15)[-1], "FizzBuzz"),
         ("0", lambda: fizzbuzz(0), [])])
    print("\n== gcd")
    run([("12 18", lambda: gcd(12, 18), 6), ("coprime", lambda: gcd(7, 5), 1), ("zero", lambda: gcd(5, 0), 5)])
    print("\n== apply_n_times")
    run([("double x3", lambda: apply_n_times(double, 1, 3), 8), ("zero times", lambda: apply_n_times(double, 5, 0), 5),
         ("lambda", lambda: apply_n_times(lambda v: v + 10, 0, 4), 40)])
