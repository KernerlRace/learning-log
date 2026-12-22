"""Упражнения к уроку 33 (backpropagation).    python course/33_exercises.py"""
from __future__ import annotations

from _check import run


class Value:
    """Число, которое помнит, как его получили. __init__ готов, остальное напиши сам.
    __add__, __mul__, relu — вернуть новый Value с parents и функцией _push, которая раздаёт градиент родителям
    (через +=). backward — построить порядок обхода, поставить self.grad = 1 и вызвать _push с конца."""

    def __init__(self, data: float, parents: tuple = ()):
        self.data = data
        self.grad = 0.0
        self.parents = parents
        self._push = lambda: None          # у исходных чисел раздавать нечего

    def __add__(self, other: Value) -> Value:
        raise NotImplementedError

    def __mul__(self, other: Value) -> Value:
        raise NotImplementedError

    def relu(self) -> Value:
        raise NotImplementedError

    def backward(self) -> None:
        raise NotImplementedError


def neuron(weights: list[Value], bias: Value, xs: list[Value]) -> Value:
    """relu(w1*x1 + w2*x2 + ... + bias) на объектах Value."""
    raise NotImplementedError


def squared_error(pred: Value, target: float) -> Value:
    """(pred - target) ** 2 через сложение и умножение: вычесть число — это прибавить Value(-target)."""
    raise NotImplementedError


def sgd_step(params: list[Value], lr: float) -> None:
    """Сдвинуть каждый параметр против градиента, а потом обнулить его grad."""
    raise NotImplementedError


def train(weight: float, bias: float, data: list[tuple[float, float]], lr: float, steps: int) -> tuple[float, float]:
    """Обучить один нейрон без relu: pred = w * x + b. На каждом шаге: сумма squared_error по всем парам (x, y),
    backward, sgd_step. Вернуть (w, b) обычными числами."""
    raise NotImplementedError


if __name__ == "__main__":
    def near(got, want):
        if isinstance(want, (list, tuple)):
            return len(got) == len(want) and all(near(g, w) for g, w in zip(got, want))
        return abs(got - want) < 1e-3

    def lesson_example():
        a, b, c = Value(2.0), Value(-3.0), Value(10.0)
        out = a * b + c
        out.backward()
        return out.data, a.grad, b.grad, c.grad

    def used_twice():
        a = Value(3.0)
        out = a * a + a                    # производная 2a + 1
        out.backward()
        return out.data, a.grad

    def relu_grad(x):
        a = Value(x)
        out = a.relu()
        out.backward()
        return out.data, a.grad

    def diamond():
        a = Value(2.0)                     # b и c оба зависят от a, out — от b и c
        b, c = a * Value(3.0), a + Value(1.0)
        out = (b * c).relu()               # 3a(a + 1), производная 6a + 3
        out.backward()
        return out.data, a.grad

    def neuron_case(bias):
        w, b, x = [Value(1.0), Value(-2.0)], Value(bias), [Value(3.0), Value(1.0)]
        out = neuron(w, b, x)
        out.backward()
        return out.data, w[0].grad, w[1].grad, b.grad

    def error_case():
        p = Value(5.0)
        out = squared_error(p, 2.0)
        out.backward()
        return out.data, p.grad

    def step_case():
        p = Value(1.0)
        p.grad = 4.0
        sgd_step([p], 0.1)
        return p.data, p.grad

    print("== Value")
    run([("a * b + c", lesson_example, (4.0, -3.0, 2.0, 1.0)), ("used twice", used_twice, (12.0, 7.0)),
         ("relu on", lambda: relu_grad(3.0), (3.0, 1.0)), ("relu off", lambda: relu_grad(-3.0), (0.0, 0.0)),
         ("diamond", diamond, (18.0, 15.0))], same=near)
    print("\n== neuron")
    run([("active", lambda: neuron_case(0.5), (1.5, 3.0, 1.0, 1.0)), ("silent", lambda: neuron_case(-5.0), (0.0, 0.0, 0.0, 0.0))],
        same=near)
    print("\n== squared_error")
    run([("five against two", error_case, (9.0, 6.0))], same=near)
    print("\n== sgd_step")
    run([("moves and resets", step_case, (0.6, 0.0))], same=near)
    print("\n== train")
    run([("learns 2x + 1", lambda: train(0.0, 0.0, [(0.0, 1.0), (1.0, 3.0), (2.0, 5.0)], 0.05, 500), (2.0, 1.0)),
         ("one step", lambda: train(0.0, 0.0, [(1.0, 1.0)], 0.1, 1), (0.2, 0.2))], same=near)
