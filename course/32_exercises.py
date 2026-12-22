"""Упражнения к уроку 32 (логистическая регрессия).    python course/32_exercises.py"""
import math

from _check import run


def sigmoid(z: float) -> float:
    """1 / (1 + e^-z) без OverflowError при очень больших и очень маленьких z."""
    raise NotImplementedError


def log_loss(truth: list[int], probs: list[float]) -> float:
    """Средний log loss. Вероятности прижать к [1e-12, 1 - 1e-12]."""
    raise NotImplementedError


def predict_proba(weights: list[float], bias: float, rows: list[list[float]]) -> list[float]:
    """Вероятность класса 1 для каждой строки: sigmoid(bias + сумма weights[j] * row[j])."""
    raise NotImplementedError


def gradients(weights: list[float], bias: float, rows: list[list[float]], truth: list[int],
              l2: float = 0.0) -> tuple[list[float], float]:
    """(dw, db): средние по примерам (p - y) * x_j и (p - y). К каждому dw[j] прибавить 2 * l2 * weights[j]."""
    raise NotImplementedError


def fit(rows: list[list[float]], truth: list[int], lr: float, steps: int, l2: float = 0.0) -> tuple[list[float], float]:
    """Обучить модель градиентным спуском с нулевых весов. Вернуть (weights, bias)."""
    raise NotImplementedError


if __name__ == "__main__":
    def near(got, want):
        if isinstance(want, (list, tuple)):
            return len(got) == len(want) and all(near(g, w) for g, w in zip(got, want))
        return abs(got - want) < 1e-4 if isinstance(want, float) else got == want

    rows = [[0.0, 1.0], [1.0, 0.0], [1.0, 2.0], [3.0, 1.0], [2.0, 3.0], [4.0, 2.0]]
    truth = [0, 0, 0, 1, 1, 1]
    xor_rows, xor_truth = [[0, 0], [0, 1], [1, 0], [1, 1]], [0, 1, 1, 0]

    def answers(data, labels, lr=0.5, steps=2000):
        w, b = fit(data, labels, lr, steps)
        return [int(p >= 0.5) for p in predict_proba(w, b, data)]

    def grad_matches():
        """Формула против численной производной в случайной точке, с L2."""
        w, b, l2, h = [0.3, -0.2], 0.1, 0.05, 1e-5
        def loss(w, b):
            return log_loss(truth, predict_proba(w, b, rows)) + l2 * sum(x * x for x in w)
        slopes = [(loss([w[0] + h, w[1]], b) - loss([w[0] - h, w[1]], b)) / (2 * h),
                  (loss([w[0], w[1] + h], b) - loss([w[0], w[1] - h], b)) / (2 * h)]
        dw, db = gradients(w, b, rows, truth, l2)
        return near(list(dw), slopes) and near(db, (loss(w, b + h) - loss(w, b - h)) / (2 * h))

    def size(l2):
        return sum(abs(x) for x in fit(rows, truth, 0.5, 1500, l2)[0])

    print("== sigmoid")
    run([("zero", lambda: sigmoid(0), 0.5), ("two", lambda: sigmoid(2), 0.880797), ("minus two", lambda: sigmoid(-2), 0.119203),
         ("huge", lambda: sigmoid(1000), 1.0), ("tiny", lambda: sigmoid(-1000), 0.0)], same=near)
    print("\n== log_loss")
    run([("unsure", lambda: log_loss([1, 0], [0.5, 0.5]), math.log(2)), ("mixed", lambda: log_loss([1, 0], [0.9, 0.2]), 0.164252),
         ("sure and right", lambda: log_loss([1, 0], [1.0, 0.0]), 0.0),
         ("sure and wrong", lambda: 25 < log_loss([1], [0.0]) < 30, True)], same=near)
    print("\n== predict_proba")
    run([("rows", lambda: predict_proba([1.0, -1.0], 0.0, [[2, 2], [3, 1]]), [0.5, 0.880797])], same=near)
    print("\n== gradients")
    run([("at zero", lambda: gradients([0.0, 0.0], 0.0, [[1.0, 2.0], [3.0, 0.0]], [1, 0]), ([0.5, -0.5], 0.0)),
         ("matches numeric", grad_matches, True)], same=near)
    print("\n== fit")
    run([("separates", lambda: answers(rows, truth), truth), ("no steps", lambda: fit(rows, truth, 0.5, 0), ([0.0, 0.0], 0.0)),
         ("L2 makes weights smaller", lambda: size(0.1) < size(0.0) / 2, True),
         ("cannot learn XOR", lambda: answers(xor_rows, xor_truth) != xor_truth, True)], same=near)
