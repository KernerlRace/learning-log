"""Упражнения к уроку 16 (модули и импорты).    python course/16_exercises.py"""
import importlib
import types

from _check import run


def module_name(path: str) -> str:
    """Путь к файлу -> имя модуля: "aiforme/core/bus.py" -> "aiforme.core.bus".
    Файл __init__.py — это сам пакет: "aiforme/core/__init__.py" -> "aiforme.core"."""
    raise NotImplementedError


def resolve_relative(current: str, target: str) -> str:
    """Относительный импорт -> полное имя. current — модуль, где написан импорт (не пакет).
    ("aiforme.core.bus", ".events") -> "aiforme.core.events"; две точки — на папку выше:
    ("aiforme.core.bus", "..config") -> "aiforme.config"."""
    raise NotImplementedError


def load(module: str, name: str):
    """Достать имя из модуля, когда оба заданы строками: load("math", "sqrt")(9) -> 3.0.
    Подсказка: importlib.import_module(...) и getattr(объект, "имя")."""
    raise NotImplementedError


def public_names(module: types.ModuleType) -> list[str]:
    """Имена модуля, которые не начинаются с "_", по алфавиту. Подсказка: dir(module)."""
    raise NotImplementedError


def load_order(deps: dict[str, list[str]]) -> list[str]:
    """deps: модуль -> что он импортирует. В каком порядке модули закончат выполняться, если импортировать их
    в порядке ключей? Зависимости всегда раньше: {"main": ["bus", "db"], "bus": ["db"], "db": []} ->
    ["db", "bus", "main"]. Есть цикл — вернуть []. Подсказка: DFS из урока 15 и три состояния модуля."""
    raise NotImplementedError


if __name__ == "__main__":
    demo = types.ModuleType("demo")
    demo.zeta, demo.alpha, demo._secret = 1, 2, 3
    print("== module_name")
    run([("file", lambda: module_name("aiforme/core/bus.py"), "aiforme.core.bus"),
         ("top", lambda: module_name("main.py"), "main"),
         ("package", lambda: module_name("aiforme/core/__init__.py"), "aiforme.core"),
         ("py inside", lambda: module_name("app/copy.pyx_tools/run.py"), "app.copy.pyx_tools.run")])
    print("\n== resolve_relative")
    run([("same folder", lambda: resolve_relative("aiforme.core.bus", ".events"), "aiforme.core.events"),
         ("one up", lambda: resolve_relative("aiforme.core.bus", "..config"), "aiforme.config"),
         ("one up, deeper", lambda: resolve_relative("aiforme.core.bus", "..wakeword.model"), "aiforme.wakeword.model"),
         ("absolute", lambda: resolve_relative("aiforme.core.bus", "json"), "json")])
    print("\n== load")
    run([("sqrt", lambda: load("math", "sqrt")(9), 3.0),
         ("submodule", lambda: load("os.path", "basename")("a/b.txt"), "b.txt")])
    print("\n== public_names")
    run([("demo", lambda: public_names(demo), ["alpha", "zeta"]),
         ("has sqrt", lambda: "sqrt" in public_names(importlib.import_module("math")), True)])
    print("\n== load_order")
    run([("chain", lambda: load_order({"main": ["bus", "db"], "bus": ["db"], "db": []}), ["db", "bus", "main"]),
         ("no deps", lambda: load_order({"a": [], "b": []}), ["a", "b"]),
         ("diamond", lambda: load_order({"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}), ["d", "b", "c", "a"]),
         ("cycle", lambda: load_order({"a": ["b"], "b": ["a"]}), []),
         ("empty", lambda: load_order({}), [])])
