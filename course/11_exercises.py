"""Упражнения к уроку 11 (рекурсия).    python course/11_exercises.py   Все решения — рекурсивные."""
from _check import run


def factorial(n: int) -> int:
    """n! = 1 * 2 * ... * n, 0! = 1."""
    raise NotImplementedError


def digit_sum(n: int) -> int:
    """Сумма цифр неотрицательного числа рекурсией: последняя цифра n % 10 + сумма цифр n // 10."""
    raise NotImplementedError


def is_palindrome(s: str) -> bool:
    """Палиндром рекурсией: крайние равны и середина s[1:-1] — палиндром."""
    raise NotImplementedError


def fast_power(x: int, n: int) -> int:
    """x ** n за O(log n) умножений, n >= 0: x^n = (x^(n//2))^2, и ещё раз на x, если n нечётное. Без **."""
    raise NotImplementedError


def flatten(nested: list) -> list:
    """Развернуть вложенные списки любой глубины: [1, [2, [3, 4]], 5] -> [1, 2, 3, 4, 5].
    Проверка, список ли это: isinstance(x, list)."""
    raise NotImplementedError


def subsets(nums: list[int]) -> list[list[int]]:
    """Все подмножества (порядок не важен — тест сравнивает без учёта порядка): [1, 2] -> [[], [1], [2], [1, 2]]."""
    raise NotImplementedError


def permutations(nums: list[int]) -> list[list[int]]:
    """Все перестановки различных чисел: [1, 2, 3] -> 6 списков. Backtracking: выбери любой ещё не взятый, иди глубже, откати."""
    raise NotImplementedError


def climb_stairs(n: int) -> int:
    """Сколькими способами подняться на n ступенек, шагая на 1 или 2: ways(n) = ways(n-1) + ways(n-2).
    Без запоминания n = 35 считается секунды (тест пометит slow), с ним — мгновенно."""
    raise NotImplementedError


if __name__ == "__main__":
    def same_lists(got, want):
        return sorted(sorted(x) for x in got) == sorted(sorted(x) for x in want)

    def same_perms(got, want):
        return sorted(got) == sorted(want)

    print("== factorial")
    run([("0", lambda: factorial(0), 1), ("5", lambda: factorial(5), 120), ("10", lambda: factorial(10), 3628800)])
    print("\n== digit_sum")
    run([("1234", lambda: digit_sum(1234), 10), ("0", lambda: digit_sum(0), 0), ("9", lambda: digit_sum(9), 9)])
    print("\n== is_palindrome")
    run([("racecar", lambda: is_palindrome("racecar"), True), ("abba", lambda: is_palindrome("abba"), True),
         ("abc", lambda: is_palindrome("abc"), False), ("empty", lambda: is_palindrome(""), True)])
    print("\n== fast_power")
    run([("2^10", lambda: fast_power(2, 10), 1024), ("x^0", lambda: fast_power(7, 0), 1), ("3^5", lambda: fast_power(3, 5), 243),
         ("2^1000", lambda: fast_power(2, 1000), 2 ** 1000)])
    print("\n== flatten")
    run([("example", lambda: flatten([1, [2, [3, 4]], 5]), [1, 2, 3, 4, 5]), ("deep", lambda: flatten([[[[]]], [[7]]]), [7]),
         ("flat", lambda: flatten([1, 2]), [1, 2])])
    print("\n== subsets")
    run([("[1, 2]", lambda: subsets([1, 2]), [[], [1], [2], [1, 2]]), ("empty", lambda: subsets([]), [[]]),
         ("3 -> 8", lambda: len(subsets([1, 2, 3])), 8)], same=lambda g, w: g == w if isinstance(w, int) else same_lists(g, w))
    print("\n== permutations")
    run([("[1, 2, 3]", lambda: permutations([1, 2, 3]),
          [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
         ("one", lambda: permutations([5]), [[5]])], same=same_perms)
    print("\n== climb_stairs")
    run([("1", lambda: climb_stairs(1), 1), ("2", lambda: climb_stairs(2), 2), ("5", lambda: climb_stairs(5), 8),
         ("35", lambda: climb_stairs(35), 14930352)])
