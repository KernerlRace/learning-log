"""Упражнения к уроку 18 (исключения).    python course/18_exercises.py"""
import json

from _check import run


class StorageError(Exception):
    """Любая проблема с хранилищем."""


class CorruptedFile(StorageError):
    """Файл есть, но прочитать его нельзя."""


def to_int(text: str, default: int | None = None) -> int | None:
    """Число из строки или default, если это не число: "42" -> 42, "abc" -> None. Поймать только ValueError."""
    raise NotImplementedError


def withdraw(balance: int, amount: int) -> int:
    """Новый баланс. amount <= 0 или больше баланса — ValueError, и в сообщении должно быть само число amount."""
    raise NotImplementedError


def parse_tasks(text: str) -> list:
    """Прочитать список задач из JSON-строки. Битый JSON или не список — CorruptedFile.
    Для битого JSON сохранить причину через `from exc`."""
    raise NotImplementedError


def retry(action, times: int, errors: tuple = (ConnectionError,)):
    """Вызвать action() и вернуть результат. При ошибке из errors — попробовать снова, всего не больше times раз.
    Попытки кончились — последняя ошибка вылетает наружу. Другие ошибки вылетают сразу."""
    raise NotImplementedError


def run_with_cleanup(action, cleanup) -> str:
    """Вызвать action(). Вернуть "ok", если он прошёл, "failed: ValueError" (имя типа), если упал с Exception.
    cleanup() вызвать ровно один раз в любом случае."""
    raise NotImplementedError


if __name__ == "__main__":
    def error_of(call):
        """Какая ошибка вылетела: (тип, текст). Ошибки не было — None."""
        try:
            call()
        except NotImplementedError:
            raise
        except Exception as exc:
            return exc
        return None

    def flaky(fails, error=ConnectionError):
        """Действие, которое первые `fails` раз падает, а потом возвращает число сделанных вызовов."""
        calls = []
        def action():
            calls.append(1)
            if len(calls) <= fails:
                raise error(f"call {len(calls)}")
            return len(calls)
        action.calls = calls
        return action

    def count_calls(action, times):
        exc = error_of(lambda: retry(action, times))
        return type(exc).__name__, len(action.calls)

    def cleaned(action):
        log = []
        return run_with_cleanup(action, lambda: log.append("clean")), log

    print("== to_int")
    run([("number", lambda: to_int("42"), 42), ("word", lambda: to_int("abc"), None),
         ("default", lambda: to_int("", 0), 0), ("negative", lambda: to_int(" -7 "), -7),
         ("only ValueError", lambda: type(error_of(lambda: to_int(None))).__name__, "TypeError")])
    print("\n== withdraw")
    run([("ok", lambda: withdraw(100, 30), 70), ("all", lambda: withdraw(100, 100), 0),
         ("too much", lambda: type(error_of(lambda: withdraw(100, 777))).__name__, "ValueError"),
         ("message", lambda: "777" in str(error_of(lambda: withdraw(100, 777))), True),
         ("zero", lambda: type(error_of(lambda: withdraw(100, 0))).__name__, "ValueError")])
    print("\n== parse_tasks")
    run([("ok", lambda: parse_tasks('[{"id": 1}]'), [{"id": 1}]),
         ("broken", lambda: type(error_of(lambda: parse_tasks("[1, 2"))).__name__, "CorruptedFile"),
         ("cause kept", lambda: isinstance(error_of(lambda: parse_tasks("[1, 2")).__cause__, json.JSONDecodeError), True),
         ("not a list", lambda: type(error_of(lambda: parse_tasks('{"a": 1}'))).__name__, "CorruptedFile")])
    print("\n== retry")
    run([("first try", lambda: retry(flaky(0), 3), 1), ("third try", lambda: retry(flaky(2), 3), 3),
         ("gives up", lambda: count_calls(flaky(9), 3), ("ConnectionError", 3)),
         ("last error", lambda: str(error_of(lambda: retry(flaky(9), 3))), "call 3"),
         ("other error at once", lambda: count_calls(flaky(9, KeyError), 3), ("KeyError", 1))])
    print("\n== run_with_cleanup")
    run([("ok", lambda: cleaned(lambda: 1), ("ok", ["clean"])),
         ("failed", lambda: cleaned(lambda: int("x")), ("failed: ValueError", ["clean"])),
         ("zero division", lambda: cleaned(lambda: 1 / 0), ("failed: ZeroDivisionError", ["clean"]))])
