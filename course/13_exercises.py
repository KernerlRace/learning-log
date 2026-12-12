"""Упражнения к уроку 13 (деревья, DFS, BFS).    python course/13_exercises.py"""
from __future__ import annotations

from collections import deque

from _check import run


class TreeNode:
    """Готово, не трогай: узел бинарного дерева, как на LeetCode."""

    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val, self.left, self.right = val, left, right


def tree(values: list) -> TreeNode | None:
    """Готово: строит дерево из списка по уровням, как на LeetCode; None — нет узла.
    [3, 9, 20, None, None, 15, 7] — дерево из урока."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q, i = deque([root]), 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


def max_depth(root: TreeNode | None) -> int:
    """Число уровней. Пустое дерево — 0."""
    raise NotImplementedError


def tree_sum(root: TreeNode | None) -> int:
    """Сумма всех значений."""
    raise NotImplementedError


def inorder(root: TreeNode | None) -> list[int]:
    """Значения в порядке левое, корень, правое."""
    raise NotImplementedError


def is_same(a: TreeNode | None, b: TreeNode | None) -> bool:
    """Одинаковы ли деревья по форме и значениям."""
    raise NotImplementedError


def invert(root: TreeNode | None) -> TreeNode | None:
    """Зеркально отразить дерево (поменять left и right в каждом узле), вернуть корень."""
    raise NotImplementedError


def has_path_sum(root: TreeNode | None, target: int) -> bool:
    """Есть ли путь от корня до ЛИСТА с суммой target. Пустое дерево — False."""
    raise NotImplementedError


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Значения по уровням: [[3], [9, 20], [15, 7]]. BFS с deque."""
    raise NotImplementedError


def right_side_view(root: TreeNode | None) -> list[int]:
    """Что видно, если смотреть на дерево справа: последний узел каждого уровня."""
    raise NotImplementedError


def is_bst(root: TreeNode | None) -> bool:
    """Дерево поиска ли это: всё в левом поддереве строго меньше узла, в правом — строго больше.
    Передавай вниз границы (low, high); начальные — float("-inf") и float("inf")."""
    raise NotImplementedError


def level_order_ref(root: TreeNode | None) -> list[list[int]]:
    """Готово: эталонный обход по уровням, чтобы проверять invert независимо от твоего level_order."""
    out, q = [], deque([root] if root else [])
    while q:
        out.append([n.val for n in q])
        q = deque(c for n in q for c in (n.left, n.right) if c)
    return out


if __name__ == "__main__":
    example = [3, 9, 20, None, None, 15, 7]
    print("== max_depth")
    run([("example", lambda: max_depth(tree(example)), 3), ("empty", lambda: max_depth(None), 0),
         ("line", lambda: max_depth(tree([1, 2, None, 3])), 3)])
    print("\n== tree_sum")
    run([("example", lambda: tree_sum(tree(example)), 54), ("empty", lambda: tree_sum(None), 0)])
    print("\n== inorder")
    run([("example", lambda: inorder(tree(example)), [9, 3, 15, 20, 7]), ("bst", lambda: inorder(tree([2, 1, 3])), [1, 2, 3])])
    print("\n== is_same")
    run([("same", lambda: is_same(tree([1, 2, 3]), tree([1, 2, 3])), True),
         ("shape", lambda: is_same(tree([1, 2]), tree([1, None, 2])), False), ("both empty", lambda: is_same(None, None), True)])
    print("\n== invert")
    run([("example", lambda: level_order_ref(invert(tree([4, 2, 7, 1, 3, 6, 9]))), [[4], [7, 2], [9, 6, 3, 1]]),
         ("empty", lambda: invert(None), None)])
    print("\n== has_path_sum")
    sample = [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]
    run([("yes", lambda: has_path_sum(tree(sample), 22), True), ("no", lambda: has_path_sum(tree([1, 2, 3]), 5), False),
         ("not a leaf", lambda: has_path_sum(tree([1, 2]), 1), False), ("empty", lambda: has_path_sum(None, 0), False)])
    print("\n== level_order")
    run([("example", lambda: level_order(tree(example)), [[3], [9, 20], [15, 7]]), ("empty", lambda: level_order(None), [])])
    print("\n== right_side_view")
    run([("example", lambda: right_side_view(tree([1, 2, 3, None, 5, None, 4])), [1, 3, 4]),
         ("left only", lambda: right_side_view(tree([1, 2])), [1, 2])])
    print("\n== is_bst")
    run([("yes", lambda: is_bst(tree([2, 1, 3])), True), ("trap", lambda: is_bst(tree([5, 1, 4, None, None, 3, 6])), False),
         ("deep trap", lambda: is_bst(tree([5, 4, 6, None, None, 3, 7])), False), ("empty", lambda: is_bst(None), True)])

