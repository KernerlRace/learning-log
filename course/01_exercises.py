"""Упражнения к уроку 01. Замени `raise NotImplementedError` своим кодом и запусти:

    python course/01_exercises.py
"""
from _check import run


def seconds_to_hms(total: int) -> str:
    """3725 секунд -> "1:02:05" (часы:минуты:секунды, минуты и секунды всегда двумя цифрами).
    Подсказка: // и %. Две цифры: f"{x:02d}" — это из урока 02, здесь можно подсмотреть."""
    raise NotImplementedError


def last_digit(n: int) -> int:
    """Последняя цифра неотрицательного числа: 1234 -> 4."""
    raise NotImplementedError


def without_last_digit(n: int) -> int:
    """Число без последней цифры: 1234 -> 123, 7 -> 0."""
    raise NotImplementedError


def is_even(n: int) -> bool:
    """True, если n чётное."""
    raise NotImplementedError


def average(a: float, b: float, c: float) -> float:
    """Среднее трёх чисел."""
    raise NotImplementedError


def celsius_to_fahrenheit(c: float) -> float:
    """F = C * 9 / 5 + 32."""
    raise NotImplementedError


if __name__ == "__main__":
    print("== seconds_to_hms")
    run([("3725", lambda: seconds_to_hms(3725), "1:02:05"),
         ("0", lambda: seconds_to_hms(0), "0:00:00"),
         ("59", lambda: seconds_to_hms(59), "0:00:59"),
         ("one day", lambda: seconds_to_hms(86400), "24:00:00")])
    print("\n== last_digit")
    run([("1234", lambda: last_digit(1234), 4), ("0", lambda: last_digit(0), 0), ("90", lambda: last_digit(90), 0)])
    print("\n== without_last_digit")
    run([("1234", lambda: without_last_digit(1234), 123), ("7", lambda: without_last_digit(7), 0)])
    print("\n== is_even")
    run([("4", lambda: is_even(4), True), ("7", lambda: is_even(7), False), ("0", lambda: is_even(0), True),
         ("-2", lambda: is_even(-2), True)])
    print("\n== average")
    run([("1 2 3", lambda: average(1, 2, 3), 2), ("halves", lambda: average(1, 2, 2), 5 / 3)],
        same=lambda got, want: abs(got - want) < 1e-9)
    print("\n== celsius_to_fahrenheit")
    run([("0", lambda: celsius_to_fahrenheit(0), 32), ("100", lambda: celsius_to_fahrenheit(100), 212),
         ("-40", lambda: celsius_to_fahrenheit(-40), -40)], same=lambda got, want: abs(got - want) < 1e-9)
