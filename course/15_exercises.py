"""Упражнения к уроку 15 (куча, графы).    python course/15_exercises.py"""
from _check import run


def k_largest(nums: list[int], k: int) -> list[int]:
    """k наибольших по убыванию, куча размера k: ([3, 1, 5, 12, 2, 11], 3) -> [12, 11, 5]."""
    raise NotImplementedError


def k_closest(points: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    """k точек, ближайших к (0, 0), от ближней к дальней (расстояния в тестах разные). Квадрат расстояния: x*x + y*y."""
    raise NotImplementedError


def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    """Слить k отсортированных списков в один. Куча из (значение, номер списка, индекс в списке): O(N log k)."""
    raise NotImplementedError


def last_stone(stones: list[int]) -> int:
    """Камни: берём два самых тяжёлых x >= y; если равны — оба исчезают, иначе остаётся камень x - y.
    Вес последнего камня или 0. ([2, 7, 4, 1, 8, 1]) -> 1. Максимальная куча через минус."""
    raise NotImplementedError


def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    """Сколько связных кусков в неориентированном графе с вершинами 0..n-1. Список смежности + DFS с visited."""
    raise NotImplementedError


def num_islands(grid: list[str]) -> int:
    """Сколько островов из "1" (соседи по 4 сторонам) в сетке строк: ["110", "010", "001"] -> 2."""
    raise NotImplementedError


def shortest_path_grid(grid: list[str]) -> int:
    """Минимум шагов из левого верхнего угла в правый нижний по клеткам "." (через "#" нельзя), 4 направления.
    Начальная клетка — 0 шагов. Нет пути или угол — стена — -1. BFS."""
    raise NotImplementedError


def course_order(n: int, prereqs: list[tuple[int, int]]) -> list[int]:
    """Курсы 0..n-1, пара (a, b) значит «чтобы взять a, нужен b». Вернуть любой допустимый порядок или [] при цикле.
    Алгоритм Кана. Тест проверяет, что порядок допустимый, а не совпадает с одним конкретным."""
    raise NotImplementedError


if __name__ == "__main__":
    def valid_order(n, prereqs):
        def check(got, want):
            if want == []:
                return got == []
            if sorted(got) != list(range(n)):
                return False
            pos = {c: i for i, c in enumerate(got)}
            return all(pos[b] < pos[a] for a, b in prereqs)
        return check

    print("== k_largest")
    run([("example", lambda: k_largest([3, 1, 5, 12, 2, 11], 3), [12, 11, 5]), ("k=1", lambda: k_largest([4, 9], 1), [9]),
         ("dups", lambda: k_largest([5, 5, 1], 2), [5, 5])])
    print("\n== k_closest")
    run([("example", lambda: k_closest([(1, 3), (-2, 2), (5, 8), (0, 1)], 2), [(0, 1), (-2, 2)]),
         ("all", lambda: k_closest([(3, 3), (1, 0)], 2), [(1, 0), (3, 3)])])
    print("\n== merge_k_sorted")
    run([("example", lambda: merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]), [1, 1, 2, 3, 4, 4, 5, 6]),
         ("with empty", lambda: merge_k_sorted([[], [0], []]), [0]), ("none", lambda: merge_k_sorted([]), [])])
    print("\n== last_stone")
    run([("example", lambda: last_stone([2, 7, 4, 1, 8, 1]), 1), ("equal", lambda: last_stone([3, 3]), 0),
         ("one", lambda: last_stone([5]), 5)])
    print("\n== count_components")
    run([("two", lambda: count_components(5, [(0, 1), (1, 2), (3, 4)]), 2), ("alone", lambda: count_components(3, []), 3),
         ("cycle", lambda: count_components(3, [(0, 1), (1, 2), (2, 0)]), 1)])
    print("\n== num_islands")
    run([("two", lambda: num_islands(["110", "010", "001"]), 2), ("big one", lambda: num_islands(["11110", "11010", "11000"]), 1),
         ("water", lambda: num_islands(["000"]), 0), ("diag", lambda: num_islands(["101", "010", "101"]), 5)])
    print("\n== shortest_path_grid")
    run([("open", lambda: shortest_path_grid(["...", "...", "..."]), 4), ("wall", lambda: shortest_path_grid([".#.", ".#.", "..."]), 4),
         ("detour", lambda: shortest_path_grid(["..#", "#..", "#.."]), 4), ("blocked", lambda: shortest_path_grid([".#", "#."]), -1),
         ("one cell", lambda: shortest_path_grid(["."]), 0), ("start wall", lambda: shortest_path_grid(["#."]), -1)])
    print("\n== course_order")
    pr = [(1, 0), (2, 0), (3, 1), (3, 2)]
    run([("diamond", lambda: course_order(4, pr), [0, 1, 2, 3])], same=valid_order(4, pr))
    run([("cycle", lambda: course_order(2, [(0, 1), (1, 0)]), [])], same=valid_order(2, [(0, 1), (1, 0)]))
    run([("no prereqs", lambda: course_order(3, []), [0, 1, 2])], same=valid_order(3, []))
