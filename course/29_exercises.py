"""Упражнения к уроку 29 (разбиение данных).    python course/29_exercises.py"""
import random

from _check import run


def split(rows: list, test_share: float, seed: int) -> tuple[list, list]:
    """(train, test). Перемешать КОПИЮ через random.Random(seed), в test — первые round(n * test_share) строк."""
    raise NotImplementedError


def k_folds(n: int, k: int) -> list[tuple[list[int], list[int]]]:
    """k пар (индексы train, индексы проверки) для индексов 0..n-1 без перемешивания. Пример с номером i проверяется
    в части i % k. (4, 2) -> [([1, 3], [0, 2]), ([0, 2], [1, 3])]."""
    raise NotImplementedError


def baseline_accuracy(train_labels: list, test_labels: list) -> float:
    """Точность на test «модели», которая всегда отвечает самым частым классом из TRAIN."""
    raise NotImplementedError


def scale(train: list[float], test: list[float]) -> tuple[list[float], list[float]]:
    """Нормировка (x - mean) / std: mean и std (деление на n) только по train, применить к обеим частям.
    Если std равно 0, делить на 1."""
    raise NotImplementedError


def split_by_group(rows: list[dict], key: str, test_groups: set) -> tuple[list[dict], list[dict]]:
    """(train, test): в test все строки, у которых row[key] входит в test_groups. Порядок строк сохранить."""
    raise NotImplementedError


def leaked(train: list[dict], test: list[dict], key: str) -> list:
    """Значения key, которые есть и в train, и в test, по возрастанию и без повторов. Пусто — утечки по key нет."""
    raise NotImplementedError


if __name__ == "__main__":
    rows = [{"who": w, "id": i} for i, w in enumerate(["ann", "bob", "ann", "cat", "bob"])]
    data = list(range(10))

    def near(got, want):
        if isinstance(want, (list, tuple)):
            return len(got) == len(want) and all(near(g, w) for g, w in zip(got, want))
        return abs(got - want) < 1e-6 if isinstance(want, float) else got == want

    print("== split")
    run([("sizes", lambda: [len(x) for x in split(data, 0.2, 1)], [8, 2]),
         ("nothing lost", lambda: sorted(sum(split(data, 0.3, 1), [])), data),
         ("repeatable", lambda: split(data, 0.3, 7) == split(data, 0.3, 7), True),
         ("shuffled", lambda: split(list(range(100)), 0.2, 1)[1] != list(range(20)), True),
         ("input kept", lambda: (split(data, 0.5, 3), data)[1], list(range(10)))])
    print("\n== k_folds")
    run([("4 by 2", lambda: k_folds(4, 2), [([1, 3], [0, 2]), ([0, 2], [1, 3])]),
         ("each once", lambda: sorted(i for _, val in k_folds(7, 3) for i in val), list(range(7))),
         ("no overlap", lambda: any(set(a) & set(b) for a, b in k_folds(7, 3)), False)])
    print("\n== baseline_accuracy")
    run([("rare class", lambda: baseline_accuracy(["no"] * 9 + ["yes"], ["no"] * 19 + ["yes"]), 0.95),
         ("train decides", lambda: baseline_accuracy([1, 1, 0], [0, 0, 0, 1]), 0.25)], same=near)
    print("\n== scale")
    run([("train stats only", lambda: scale([0.0, 10.0], [5.0, 20.0]), ([-1.0, 1.0], [0.0, 3.0])),
         ("constant", lambda: scale([4.0, 4.0], [5.0]), ([0.0, 0.0], [1.0]))], same=near)
    print("\n== split_by_group")
    run([("by person", lambda: [[r["id"] for r in part] for part in split_by_group(rows, "who", {"ann"})], [[1, 3, 4], [0, 2]])])
    print("\n== leaked")
    run([("random split leaks", lambda: leaked(rows[:3], rows[3:], "who"), ["bob"]),
         ("group split", lambda: leaked([rows[1], rows[4]], [rows[0], rows[2]], "who"), []),
         ("sorted once", lambda: leaked(rows, rows, "who"), ["ann", "bob", "cat"])])
