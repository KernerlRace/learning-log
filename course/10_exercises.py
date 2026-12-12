"""Упражнения к уроку 10 (стек, очередь, deque).    python course/10_exercises.py"""
from _check import run


def valid_brackets(s: str) -> bool:
    """Правильно ли закрыты скобки ()[]{}: "([]{})" -> True, "(]" -> False, "((" -> False."""
    raise NotImplementedError


def remove_adjacent_pairs(s: str) -> str:
    """Убирать соседние одинаковые буквы, пока можно: "abbaca" -> "ca" (bb уходит, потом aa). Стек."""
    raise NotImplementedError


def eval_rpn(tokens: list[str]) -> int:
    """Посчитать выражение в обратной польской записи: ["2", "1", "+", "3", "*"] -> 9, то есть (2 + 1) * 3.
    Операции + - * и /; деление округляется К НУЛЮ: int(a / b). Число — в стек, операция снимает два."""
    raise NotImplementedError


def next_greater(nums: list[int]) -> list[int]:
    """Для каждого элемента — ближайший больший справа, или -1: [2, 1, 2, 4, 3] -> [4, 2, 4, -1, -1].
    Монотонный стек, O(n)."""
    raise NotImplementedError


def days_until_warmer(temps: list[int]) -> list[int]:
    """Через сколько дней станет теплее, или 0: [73, 74, 75, 71, 69, 72, 76, 73] -> [1, 1, 4, 2, 1, 1, 0, 0].
    Тот же монотонный стек, но в ответ пишется разница индексов."""
    raise NotImplementedError


def moving_average(nums: list[int], k: int) -> list[float]:
    """Среднее последних k чисел после каждого нового (пока чисел меньше k — среднее всех, что есть).
    ([1, 10, 3, 5], 3) -> [1.0, 5.5, 4.666..., 6.0]. deque(maxlen=k) и бегущая сумма."""
    raise NotImplementedError


def hot_potato(names: list[str], k: int) -> str:
    """Игроки стоят по кругу, считают от 1 до k (k >= 1); k-й по счёту выбывает, счёт начинается заново со следующего.
    Кто останется? (["a", "b", "c", "d"], 2): выбывают b, d, c -> "a".
    Очередь: k-1 раз переставить первого в конец, потом выбросить первого."""
    raise NotImplementedError


if __name__ == "__main__":
    def close(got, want):
        return len(got) == len(want) and all(abs(g - w) < 1e-9 for g, w in zip(got, want))

    print("== valid_brackets")
    run([("ok", lambda: valid_brackets("([]{})"), True), ("cross", lambda: valid_brackets("(]"), False),
         ("open", lambda: valid_brackets("(("), False), ("close first", lambda: valid_brackets(")("), False),
         ("empty", lambda: valid_brackets(""), True)])
    print("\n== remove_adjacent_pairs")
    run([("abbaca", lambda: remove_adjacent_pairs("abbaca"), "ca"), ("all", lambda: remove_adjacent_pairs("aa"), ""),
         ("none", lambda: remove_adjacent_pairs("abc"), "abc")])
    print("\n== eval_rpn")
    run([("example", lambda: eval_rpn(["2", "1", "+", "3", "*"]), 9), ("div", lambda: eval_rpn(["4", "13", "5", "/", "+"]), 6),
         ("neg div", lambda: eval_rpn(["-7", "2", "/"]), -3), ("one", lambda: eval_rpn(["42"]), 42)])
    print("\n== next_greater")
    big = list(range(10_000, 0, -1))
    run([("example", lambda: next_greater([2, 1, 2, 4, 3]), [4, 2, 4, -1, -1]), ("empty", lambda: next_greater([]), []),
         ("big falling", lambda: next_greater(big)[-1], -1)])
    print("\n== days_until_warmer")
    run([("example", lambda: days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0]),
         ("same", lambda: days_until_warmer([30, 30]), [0, 0])])
    print("\n== moving_average")
    run([("example", lambda: moving_average([1, 10, 3, 5], 3), [1.0, 5.5, 14 / 3, 6.0])], same=close)
    print("\n== hot_potato")
    run([("example", lambda: hot_potato(["a", "b", "c", "d"], 2), "a"), ("k=1", lambda: hot_potato(["a", "b", "c"], 1), "c"),
         ("alone", lambda: hot_potato(["x"], 5), "x")])
