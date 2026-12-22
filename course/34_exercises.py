"""Упражнения к уроку 34 (токены и attention).    python course/34_exercises.py"""
import math

from _check import run


def softmax(scores: list[float], temperature: float = 1.0) -> list[float]:
    """Вероятности из чисел. Поделить на temperature, вычесть максимум, потом exp и нормировка.
    Числа -inf должны дать 0 (хотя бы одно число конечное)."""
    raise NotImplementedError


def matmul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    """Умножение матриц (n, k) на (k, m) -> (n, m). Размеры не сходятся — ValueError."""
    raise NotImplementedError


def attention(q: list[list[float]], k: list[list[float]], v: list[list[float]],
              causal: bool = False) -> tuple[list[list[float]], list[list[float]]]:
    """(output, weights). weights = softmax по строкам от Q·Kᵀ / √d, где d — длина строки k; output = weights · V.
    causal=True: токен i не видит токены j > i (score = -inf)."""
    raise NotImplementedError


def most_common_pair(tokens: list[str]) -> tuple[str, str] | None:
    """Самая частая пара соседей. При равенстве — та, что встретилась раньше. Меньше двух токенов — None."""
    raise NotImplementedError


def merge_pair(tokens: list[str], pair: tuple[str, str]) -> list[str]:
    """Склеить каждое вхождение пары слева направо: (["a", "b", "a", "b"], ("a", "b")) -> ["ab", "ab"]."""
    raise NotImplementedError


def bpe(text: str, merges: int) -> list[str]:
    """Начать с отдельных символов и merges раз склеить самую частую пару. Пары кончились — остановиться."""
    raise NotImplementedError


if __name__ == "__main__":
    def near(got, want):
        if isinstance(want, (list, tuple)):
            return len(got) == len(want) and all(near(g, w) for g, w in zip(got, want))
        return abs(got - want) < 1e-4 if isinstance(want, float) else got == want

    def error_name(call):
        try:
            call()
        except NotImplementedError:
            raise
        except Exception as exc:
            return type(exc).__name__
        return "no error"

    eye = [[1.0, 0.0], [0.0, 1.0]]
    inf = float("inf")
    print("== softmax")
    run([("equal", lambda: softmax([1.0, 1.0]), [0.5, 0.5]), ("three", lambda: softmax([1.0, 2.0, 3.0]), [0.090031, 0.244728, 0.665241]),
         ("huge numbers", lambda: softmax([1000.0, 1000.0]), [0.5, 0.5]), ("minus inf", lambda: softmax([-inf, 0.0]), [0.0, 1.0]),
         ("cold is sharper", lambda: softmax([1.0, 2.0], 0.5)[1] > softmax([1.0, 2.0])[1], True)], same=near)
    print("\n== matmul")
    run([("2x2", lambda: matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]), [[19, 22], [43, 50]]),
         ("1x3 by 3x1", lambda: matmul([[1, 2, 3]], [[1], [1], [1]]), [[6]]),
         ("bad sizes", lambda: error_name(lambda: matmul([[1, 2]], [[1, 2]])), "ValueError")])
    print("\n== attention")
    run([("same tokens: average", lambda: attention([[1.0], [1.0]], [[1.0], [1.0]], [[2.0], [4.0]]),
          ([[3.0], [3.0]], [[0.5, 0.5], [0.5, 0.5]])),
         ("divides by sqrt(d)", lambda: attention(eye, eye, eye)[1], [[0.669762, 0.330238], [0.330238, 0.669762]]),
         ("causal", lambda: attention([[1.0]] * 3, [[1.0]] * 3, [[3.0], [6.0], [9.0]], causal=True),
          ([[3.0], [4.5], [6.0]], [[1.0, 0.0, 0.0], [0.5, 0.5, 0.0], [1 / 3, 1 / 3, 1 / 3]])),
         ("one query, two keys", lambda: attention([[0.0, 0.0]], eye, [[1.0, 2.0, 3.0], [3.0, 2.0, 1.0]])[0], [[2.0, 2.0, 2.0]])],
        same=near)
    print("\n== most_common_pair")
    run([("low lower", lambda: most_common_pair(list("low_lower")), ("l", "o")), ("tie: first", lambda: most_common_pair(["a", "b", "c"]), ("a", "b")),
         ("too short", lambda: most_common_pair(["a"]), None)])
    print("\n== merge_pair")
    run([("example", lambda: merge_pair(["a", "b", "a", "b"], ("a", "b")), ["ab", "ab"]),
         ("overlap", lambda: merge_pair(["a", "a", "a"], ("a", "a")), ["aa", "a"]),
         ("nothing", lambda: merge_pair(["a", "c"], ("a", "b")), ["a", "c"])])
    print("\n== bpe")
    run([("two merges", lambda: bpe("low_lower", 2), ["low", "_", "low", "e", "r"]), ("no merges", lambda: bpe("ab", 0), ["a", "b"]),
         ("runs out", lambda: bpe("ab", 9), ["ab"])])
