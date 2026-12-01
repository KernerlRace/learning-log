"""Упражнения к уроку 04 (циклы).    python course/04_exercises.py"""
from _check import run


def sum_to(n: int) -> int:
    """1 + 2 + ... + n циклом (без формулы). sum_to(0) == 0."""
    raise NotImplementedError


def digit_sum(n: int) -> int:
    """Сумма цифр неотрицательного числа через while, // и %: 1234 -> 10. Без str()."""
    raise NotImplementedError


def count_greater(nums: list[int], k: int) -> int:
    """Сколько чисел строго больше k."""
    raise NotImplementedError


def first_negative_index(nums: list[int]) -> int:
    """Индекс первого отрицательного числа, -1 если нет. Используй enumerate."""
    raise NotImplementedError


def fizzbuzz(n: int) -> list[str]:
    """Список для чисел 1..n: 'Fizz' / 'Buzz' / 'FizzBuzz' / само число строкой."""
    raise NotImplementedError


def is_prime(n: int) -> bool:
    """Простое ли число. 0 и 1 не простые. Делители достаточно проверять, пока d * d <= n."""
    raise NotImplementedError


if __name__ == "__main__":
    print("== sum_to")
    run([("10", lambda: sum_to(10), 55), ("0", lambda: sum_to(0), 0), ("1", lambda: sum_to(1), 1)])
    print("\n== digit_sum")
    run([("1234", lambda: digit_sum(1234), 10), ("0", lambda: digit_sum(0), 0), ("1000", lambda: digit_sum(1000), 1)])
    print("\n== count_greater")
    run([("example", lambda: count_greater([1, 5, 3, 7], 3), 2), ("empty", lambda: count_greater([], 0), 0)])
    print("\n== first_negative_index")
    run([("middle", lambda: first_negative_index([3, -1, -2]), 1), ("none", lambda: first_negative_index([1, 2]), -1),
         ("empty", lambda: first_negative_index([]), -1)])
    print("\n== fizzbuzz")
    run([("15", lambda: fizzbuzz(15), ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz",
                                        "13", "14", "FizzBuzz"]),
         ("0", lambda: fizzbuzz(0), [])])
    print("\n== is_prime")
    run([(str(n), (lambda n=n: is_prime(n)), v) for n, v in
         [(0, False), (1, False), (2, True), (9, False), (17, True), (97, True), (1_000_003, True),
          (1_000_001, False)]])
