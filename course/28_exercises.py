"""Упражнения к уроку 28 (статистика).    python course/28_exercises.py"""
import random

from _check import run


def median(nums: list[float]) -> float:
    """Медиана: середина отсортированного списка, для чётной длины — среднее двух средних. Вход не менять."""
    raise NotImplementedError


def std(nums: list[float], sample: bool = False) -> float:
    """Стандартное отклонение. sample=False — делить на n, sample=True — на n - 1."""
    raise NotImplementedError


def percentile(nums: list[float], p: float) -> float:
    """Перцентиль: элемент отсортированного списка с номером ceil(p / 100 * n), считая с 1 (не меньше 1).
    ([10, 20, 30, 40], 50) -> 20."""
    raise NotImplementedError


def posterior(prior: float, hit_rate: float, false_alarm: float) -> float:
    """Байес: вероятность болезни при положительном тесте. prior — доля больных, hit_rate — P(+ | болен),
    false_alarm — P(+ | здоров). (0.01, 0.9, 0.05) -> примерно 0.154."""
    raise NotImplementedError


def bootstrap_ci(values: list[float], rounds: int, rng: random.Random) -> tuple[float, float]:
    """95% интервал для среднего. rounds раз: выборка rng.choices(values, k=len(values)) и её среднее.
    Отсортировать средние, вернуть элементы с индексами int(0.025 * rounds) и int(0.975 * rounds) - 1."""
    raise NotImplementedError


if __name__ == "__main__":
    def near(got, want):
        if isinstance(want, tuple):
            return len(got) == len(want) and all(near(g, w) for g, w in zip(got, want))
        return got == want if isinstance(want, (bool, list)) else abs(got - want) < 1e-6

    def unchanged():
        nums = [3, 1, 2]
        median(nums)
        return nums

    def width(n):
        low, high = bootstrap_ci([0, 1] * (n // 2), 400, random.Random(1))
        return high - low

    print("== median")
    run([("odd", lambda: median([5, 1, 3]), 3), ("even", lambda: median([4, 1, 3, 2]), 2.5),
         ("outlier", lambda: median([30, 32, 35, 31, 900]), 32), ("input kept", unchanged, [3, 1, 2])], same=near)
    print("\n== std")
    run([("population", lambda: std([2, 4, 4, 4, 5, 5, 7, 9]), 2.0), ("same values", lambda: std([5, 5, 5]), 0.0),
         ("sample", lambda: std([1, 2, 3, 4], sample=True), 1.2909944487)], same=near)
    print("\n== percentile")
    run([("p50", lambda: percentile([40, 10, 30, 20], 50), 20), ("p95", lambda: percentile(list(range(1, 101)), 95), 95),
         ("p100", lambda: percentile([1, 2, 3], 100), 3), ("p0", lambda: percentile([1, 2, 3], 0), 1)], same=near)
    print("\n== posterior")
    run([("rare", lambda: posterior(0.01, 0.9, 0.05), 0.1538461538), ("common", lambda: posterior(0.5, 0.9, 0.1), 0.9),
         ("perfect test", lambda: posterior(0.001, 1.0, 0.0), 1.0)], same=near)
    print("\n== bootstrap_ci")
    run([("no spread", lambda: bootstrap_ci([3, 3, 3], 100, random.Random(0)), (3.0, 3.0)),
         ("exact", lambda: bootstrap_ci([1] * 85 + [0] * 15, 1000, random.Random(0)), (0.78, 0.92)),
         ("4x data, about 2x narrower", lambda: 1.6 < width(100) / width(400) < 2.5, True)], same=near)
