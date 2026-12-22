"""Упражнения к уроку 30 (метрики).    python course/30_exercises.py"""
from _check import run


def confusion(truth: list[int], pred: list[int]) -> dict[str, int]:
    """{"tp": .., "fp": .., "fn": .., "tn": ..}. Метки 1 и 0."""
    raise NotImplementedError


def precision_recall_f1(truth: list[int], pred: list[int]) -> tuple[float, float, float]:
    """(precision, recall, F1). Где знаменатель 0, значение 0.0."""
    raise NotImplementedError


def at_threshold(scores: list[float], threshold: float) -> list[int]:
    """Оценки -> метки: 1, если score >= threshold, иначе 0."""
    raise NotImplementedError


def best_threshold(truth: list[int], scores: list[float], fp_cost: float, fn_cost: float) -> float:
    """Порог из самих scores, при котором fp * fp_cost + fn * fn_cost меньше всего. При равенстве — меньший порог."""
    raise NotImplementedError


def roc_auc(truth: list[int], scores: list[float]) -> float:
    """Доля пар (один «да», один «нет»), где у «да» оценка выше; равные оценки дают половину. Перебор пар — нормально.
    В тестах есть оба класса."""
    raise NotImplementedError


def calibration(truth: list[int], scores: list[float], bins: int) -> list[tuple[float, float, int]]:
    """Делим [0, 1] на bins равных корзин: номер — min(int(score * bins), bins - 1). Для каждой НЕПУСТОЙ корзины по
    порядку: (средняя оценка, доля «да», сколько примеров)."""
    raise NotImplementedError


if __name__ == "__main__":
    def near(got, want):
        if isinstance(want, (list, tuple)):
            return len(got) == len(want) and all(near(g, w) for g, w in zip(got, want))
        return abs(got - want) < 1e-6 if isinstance(want, float) else got == want

    truth, pred = [1, 1, 1, 0, 0, 0, 0, 0], [1, 1, 0, 1, 0, 0, 0, 0]
    y, s = [1, 1, 0, 1, 0, 0], [0.9, 0.8, 0.7, 0.4, 0.3, 0.1]
    print("== confusion")
    run([("example", lambda: dict(confusion(truth, pred)), {"tp": 2, "fp": 1, "fn": 1, "tn": 4}),
         ("all no", lambda: dict(confusion([1, 0], [0, 0])), {"tp": 0, "fp": 0, "fn": 1, "tn": 1})])
    print("\n== precision_recall_f1")
    run([("example", lambda: precision_recall_f1(truth, pred), (2 / 3, 2 / 3, 2 / 3)),
         ("uneven", lambda: precision_recall_f1([1, 1, 1, 1], [1, 0, 0, 0]), (1.0, 0.25, 0.4)),
         ("never says yes", lambda: precision_recall_f1([1] * 10 + [0] * 990, [0] * 1000), (0.0, 0.0, 0.0))], same=near)
    print("\n== at_threshold")
    run([("includes equal", lambda: at_threshold([0.2, 0.5, 0.9], 0.5), [0, 1, 1])])
    print("\n== best_threshold")
    run([("misses are dear", lambda: best_threshold(y, s, 1, 20), 0.4),
         ("alarms are dear", lambda: best_threshold(y, s, 20, 1), 0.8),
         ("tie: smaller", lambda: best_threshold(y, s, 1, 1), 0.4)], same=near)
    print("\n== roc_auc")
    run([("example", lambda: roc_auc(y, s), 8 / 9), ("perfect", lambda: roc_auc([0, 1], [0.1, 0.2]), 1.0),
         ("all equal", lambda: roc_auc([0, 1, 0, 1], [0.5] * 4), 0.5), ("reversed", lambda: roc_auc([1, 0], [0.1, 0.2]), 0.0)],
        same=near)
    print("\n== calibration")
    run([("two bins", lambda: calibration([0, 1, 1, 1], [0.2, 0.4, 0.8, 1.0], 2), [(0.3, 0.5, 2), (0.9, 1.0, 2)]),
         ("skips empty", lambda: calibration([1, 0], [0.95, 0.05], 10), [(0.05, 0.0, 1), (0.95, 1.0, 1)])], same=near)
