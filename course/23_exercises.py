"""Упражнения к уроку 23 (тесты).    python course/23_exercises.py

Функции check_* — это твои тесты. Им передают реализацию: правильная должна пройти молча, сломанная — вызвать
AssertionError."""
from _check import run


def check_average(average) -> None:
    """average(nums) -> среднее; для пустого списка 0.0. Напиши assert'ы, которые поймают: целочисленное деление
    вместо обычного и падение на пустом списке. Упасть average может с ZeroDivisionError: поймай её и преврати
    в `assert False`."""
    raise NotImplementedError


def check_unique(unique) -> None:
    """unique(items) -> новый список без повторов, порядок первых появлений сохранён, исходный список не изменён.
    Поймай: потерянный порядок, изменённый вход, удаление только соседних повторов."""
    raise NotImplementedError


def check_clamp(clamp) -> None:
    """clamp(x, low, high) -> x, прижатый к отрезку [low, high]. Поймай ошибку на каждой из двух границ
    и случай, когда x внутри отрезка."""
    raise NotImplementedError


def check_withdraw(withdraw) -> None:
    """withdraw(balance, amount) -> новый баланс. Больше баланса — ValueError. Снять ровно всё — можно.
    Поймай: ошибка не бросается; ровно всё снять нельзя."""
    raise NotImplementedError


class FakeClock:
    """Подделка часов: FakeClock(100).now() -> 100; после advance(5) now() -> 105. Время само не идёт."""

    def __init__(self, start: float = 0):
        raise NotImplementedError


def send_reminders(tasks: list[dict], now, send) -> int:
    """Для каждой задачи с task["due"] <= now() вызвать send(task["title"]) по порядку. Вернуть, сколько отправлено.
    now — функция без параметров, вызвать её один раз; send — функция от текста."""
    raise NotImplementedError


if __name__ == "__main__":
    def passes(check, impl) -> bool:
        """True — проверка пропустила реализацию, False — поймала её через AssertionError."""
        try:
            check(impl)
        except AssertionError:
            return False
        return True

    def unique_ok(items):
        return list(dict.fromkeys(items))

    def unique_mutates(items):
        result = list(dict.fromkeys(items))
        items[:] = result
        return result

    def unique_neighbours(items):
        return [x for i, x in enumerate(items) if i == 0 or items[i - 1] != x]

    def withdraw_ok(balance, amount):
        if amount > balance:
            raise ValueError(amount)
        return balance - amount

    def withdraw_strict(balance, amount):
        if amount >= balance:
            raise ValueError(amount)
        return balance - amount

    def clock_story():
        clock = FakeClock(100)
        first = clock.now()
        clock.advance(5)
        clock.advance(1)
        return first, clock.now(), clock.now()

    def reminded(due_list, at):
        sent, asked = [], []
        tasks = [{"title": f"t{i}", "due": due} for i, due in enumerate(due_list)]
        def now():
            asked.append(1)
            return at
        return send_reminders(tasks, now, sent.append), sent, len(asked)

    print("== check_average")
    run([("good one passes", lambda: passes(check_average, lambda n: sum(n) / len(n) if n else 0.0), True),
         ("catches //", lambda: passes(check_average, lambda n: sum(n) // len(n) if n else 0.0), False),
         ("catches crash on empty", lambda: passes(check_average, lambda n: sum(n) / len(n)), False)])
    print("\n== check_unique")
    run([("good one passes", lambda: passes(check_unique, unique_ok), True),
         ("catches lost order", lambda: passes(check_unique, lambda x: sorted(set(x), reverse=x[:1] < x[-1:])), False),
         ("catches changed input", lambda: passes(check_unique, unique_mutates), False),
         ("catches neighbours only", lambda: passes(check_unique, unique_neighbours), False)])
    print("\n== check_clamp")
    run([("good one passes", lambda: passes(check_clamp, lambda x, a, b: max(a, min(x, b))), True),
         ("catches no low", lambda: passes(check_clamp, lambda x, a, b: min(x, b)), False),
         ("catches no high", lambda: passes(check_clamp, lambda x, a, b: max(x, a)), False),
         ("catches always edge", lambda: passes(check_clamp, lambda x, a, b: a if x < b else b), False)])
    print("\n== check_withdraw")
    run([("good one passes", lambda: passes(check_withdraw, withdraw_ok), True),
         ("catches no error", lambda: passes(check_withdraw, lambda b, a: b - a), False),
         ("catches strict", lambda: passes(check_withdraw, withdraw_strict), False)])
    print("\n== FakeClock")
    run([("moves only by hand", clock_story, (100, 106, 106)), ("default", lambda: FakeClock().now(), 0)])
    print("\n== send_reminders")
    run([("due and not due", lambda: reminded([5, 20, 10], 10), (2, ["t0", "t2"], 1)),
         ("nothing", lambda: reminded([], 10), (0, [], 1))])
