"""Упражнения к уроку 31 (градиентный спуск).    python course/31_exercises.py"""
from _check import run


def mse(w: float, b: float, xs: list[float], ys: list[float]) -> float:
    """Средний квадрат ошибки модели w * x + b."""
    raise NotImplementedError


def gradient(w: float, b: float, xs: list[float], ys: list[float]) -> tuple[float, float]:
    """(dw, db) — производные mse по w и по b, по формуле из урока."""
    raise NotImplementedError


def numeric_slope(f, x: float, h: float = 1e-5) -> float:
    """Численная производная функции f в точке x: (f(x + h) - f(x - h)) / (2 * h)."""
    raise NotImplementedError


def fit_line(xs: list[float], ys: list[float], lr: float, steps: int) -> tuple[float, float]:
    """Обучить прямую: начать с w = b = 0 и сделать steps шагов против градиента. Вернуть (w, b)."""
    raise NotImplementedError


def loss_history(xs: list[float], ys: list[float], lr: float, steps: int) -> list[float]:
    """mse до обучения и после каждого шага: steps + 1 чисел. По такому списку рисуют кривую обучения."""
    raise NotImplementedError


def predict_many(weights: list[float], bias: float, rows: list[list[float]]) -> list[float]:
    """То же для многих признаков: для каждой строки bias + сумма weights[j] * row[j]."""
    raise NotImplementedError


if __name__ == "__main__":
    def near(got, want):
        if isinstance(want, (list, tuple)):
            return len(got) == len(want) and all(near(g, w) for g, w in zip(got, want))
        return abs(got - want) < 1e-4 if isinstance(want, float) else got == want

    xs, ys = [0.0, 1.0, 2.0, 3.0], [1.0, 3.0, 5.0, 7.0]          # y = 2x + 1

    def falls():
        hist = loss_history(xs, ys, 0.05, 50)
        return len(hist), all(b < a for a, b in zip(hist, hist[1:]))

    print("== mse")
    run([("perfect", lambda: mse(2, 1, xs, ys), 0.0), ("zero model", lambda: mse(0, 0, xs, ys), 21.0)], same=near)
    print("\n== gradient")
    run([("at zero", lambda: gradient(0, 0, xs, ys), (-17.0, -8.0)), ("at the bottom", lambda: gradient(2, 1, xs, ys), (0.0, 0.0)),
         ("one point", lambda: gradient(1, 0, [3.0], [1.0]), (12.0, 4.0))], same=near)
    print("\n== numeric_slope")
    run([("x squared", lambda: numeric_slope(lambda x: x * x, 3.0), 6.0),
         ("constant", lambda: numeric_slope(lambda x: 5.0, 1.0), 0.0)], same=near)
    print("\n== fit_line")
    run([("finds 2x + 1", lambda: fit_line(xs, ys, 0.1, 2000), (2.0, 1.0)), ("no steps", lambda: fit_line(xs, ys, 0.1, 0), (0.0, 0.0)),
         ("one step", lambda: fit_line(xs, ys, 0.1, 1), (1.7, 0.8))], same=near)
    print("\n== loss_history")
    run([("starts at 21", lambda: loss_history(xs, ys, 0.05, 3)[0], 21.0), ("falls every step", falls, (51, True)),
         ("lr too big: grows", lambda: loss_history(xs, ys, 1.0, 10)[-1] > 21, True)], same=near)
    print("\n== predict_many")
    run([("two features", lambda: predict_many([2.0, -1.0], 0.5, [[1, 1], [0, 3]]), [1.5, -2.5]),
         ("no features", lambda: predict_many([], 0.5, [[], []]), [0.5, 0.5])], same=near)
