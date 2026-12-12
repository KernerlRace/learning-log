"""Упражнения к уроку 12 (классы, связный список).    python course/12_exercises.py"""
from __future__ import annotations

from _check import run


class ListNode:
    """Готово, не трогай: узел связного списка, как на LeetCode."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


def build(values: list[int]) -> ListNode | None:
    """Готово: [1, 2, 3] -> 1 -> 2 -> 3. Прочитай, как это сделано."""
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    """Обратно в обычный список: 1 -> 2 -> 3 -> [1, 2, 3]. Обход while node."""
    raise NotImplementedError


def length(head: ListNode | None) -> int:
    """Сколько узлов в списке."""
    raise NotImplementedError


def reverse_list(head: ListNode | None) -> ListNode | None:
    """Развернуть список, вернуть новую голову. Три указателя: prev, head, nxt."""
    raise NotImplementedError


def middle_node(head: ListNode) -> ListNode:
    """Средний узел; при чётной длине — второй из двух средних: 1-2-3-4 -> узел 3. Быстрый и медленный, один проход."""
    raise NotImplementedError


def merge_sorted(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    """Слить два отсортированных списка в один отсортированный, переставляя узлы.
    Подсказка: фиктивная голова dummy = ListNode(), хвост tail = dummy, цепляй к tail меньший узел."""
    raise NotImplementedError


class MinStack:
    """Стек, который отдаёт минимум за O(1): push, pop, top, get_min.
    Идея: рядом с каждым значением храни минимум на момент, когда его положили, — например, стек пар (значение, минимум)."""

    def __init__(self):
        raise NotImplementedError

    def push(self, x: int) -> None:
        raise NotImplementedError

    def pop(self) -> None:
        raise NotImplementedError

    def top(self) -> int:
        raise NotImplementedError

    def get_min(self) -> int:
        raise NotImplementedError


class BankAccount:
    """Счёт с историей: deposit(x) и withdraw(x) возвращают новый баланс; снять больше, чем есть, или сумму <= 0 —
    raise ValueError (баланс не меняется). history() — список операций: [("deposit", 100), ("withdraw", 30)]."""

    def __init__(self, owner: str):
        raise NotImplementedError

    def deposit(self, amount: int) -> int:
        raise NotImplementedError

    def withdraw(self, amount: int) -> int:
        raise NotImplementedError

    def history(self) -> list[tuple[str, int]]:
        raise NotImplementedError


def min_stack_story() -> list:
    s = MinStack()
    s.push(5)
    s.push(2)
    s.push(7)
    out = [s.get_min(), s.top()]
    s.pop()
    s.pop()
    out.append(s.get_min())
    s.push(1)
    out.append(s.get_min())
    return out


def bank_story() -> list:
    acc = BankAccount("me")
    out = [acc.deposit(100), acc.withdraw(30)]
    try:
        acc.withdraw(1000)
        out.append("no error")
    except ValueError:
        out.append("ValueError")
    out.append(acc.history())
    return out


if __name__ == "__main__":
    print("== to_list")
    run([("123", lambda: to_list(build([1, 2, 3])), [1, 2, 3]), ("empty", lambda: to_list(None), [])])
    print("\n== length")
    run([("3", lambda: length(build([4, 5, 6])), 3), ("empty", lambda: length(None), 0)])
    print("\n== reverse_list")
    run([("123", lambda: to_list(reverse_list(build([1, 2, 3]))), [3, 2, 1]), ("one", lambda: to_list(reverse_list(build([1]))), [1]),
         ("empty", lambda: to_list(reverse_list(None)), [])])
    print("\n== middle_node")
    run([("odd", lambda: middle_node(build([1, 2, 3, 4, 5])).val, 3), ("even", lambda: middle_node(build([1, 2, 3, 4])).val, 3),
         ("one", lambda: middle_node(build([9])).val, 9)])
    print("\n== merge_sorted")
    run([("example", lambda: to_list(merge_sorted(build([1, 2, 4]), build([1, 3, 4]))), [1, 1, 2, 3, 4, 4]),
         ("one empty", lambda: to_list(merge_sorted(None, build([0]))), [0]), ("both empty", lambda: to_list(merge_sorted(None, None)), [])])
    print("\n== MinStack")
    run([("story", min_stack_story, [2, 7, 5, 1])])
    print("\n== BankAccount")
    run([("story", bank_story, [100, 70, "ValueError", [("deposit", 100), ("withdraw", 30)]])])
