# 18. Исключения: try, except, raise

**Зачем:** файл пропал, сеть упала, пользователь ввёл буквы вместо числа. Хорошая программа не падает с непонятной
ошибкой и не делает вид, что всё в порядке. На ревью кода обработку ошибок смотрят одной из первых.

## Поймать ошибку

```python
try:
    age = int(text)
except ValueError:             # ловим ровно то, чего ждём
    age = None
```

Python бросает исключение, и выполнение **прыгает** из `try` в подходящий `except`. Если подходящего нет, исключение
летит выше, в вызвавшую функцию, и так до самого верха — отсюда и цепочка в traceback.

```python
except (KeyError, TypeError) as exc:     # несколько типов; exc — сам объект ошибки
    print(type(exc).__name__, exc)
```

## Главная ошибка новичка

```python
try:
    result = calculate(data)
except:                        # ПЛОХО: ловит всё, даже опечатку в имени переменной и Ctrl+C
    pass                       # ПЛОХО: молчит. Баг будешь искать неделю
```

Правила: ловить **конкретный** тип; держать в `try` как можно меньше строк; ловить там, где понятно, что делать
дальше. Не понятно — пусть летит.

## else и finally

```python
try:
    f = open(path, encoding="utf-8")
except FileNotFoundError:
    data = []
else:                          # ошибки не было
    data = f.readlines()
    f.close()
finally:                       # выполнится ВСЕГДА: и после ошибки, и после return
    print("готово")
```

`with` из урока 17 — это готовый `try/finally` для закрытия файла.

## Бросить ошибку самому

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount}")
    return balance - amount
```

Проверяй вход в начале функции и пиши в сообщении, **что пришло**. Вернуть `-1` или `None` хуже: вызвавший забудет
проверить, и ошибка всплывёт далеко от причины.

| Тип | Когда |
|---|---|
| `ValueError` | тип верный, значение нет: `int("abc")` |
| `TypeError` | не тот тип: `"a" + 1` |
| `KeyError`, `IndexError` | нет ключа, индекса |
| `FileNotFoundError` | нет файла |

## Свои классы ошибок

```python
class StorageError(Exception):
    """Любая проблема с хранилищем задач."""

class CorruptedFile(StorageError):
    pass

try:
    data = json.loads(text)
except json.JSONDecodeError as exc:
    raise CorruptedFile(f"{path} is not valid JSON") from exc     # from сохраняет исходную причину
```

`except StorageError` поймает и `CorruptedFile`: ловится и сам класс, и все его наследники. Поэтому более конкретный
`except` ставят **выше** общего.

## Повторить попытку

Сеть иногда падает на секунду. Повторяют несколько раз, но только для временных ошибок и с пределом попыток. Если
все попытки кончились, последняя ошибка должна вылететь наружу, а не потеряться. Внутри `except` голый `raise` без
аргументов бросает ту же ошибку дальше.

## Проверь себя

- Чем плох `except: pass`?
- Когда выполняется `finally`?
- Почему `raise ValueError` лучше, чем вернуть `-1`?
- Почему `except StorageError` поймает `CorruptedFile`, и в каком порядке ставить эти `except`?

## Упражнения

`python course/18_exercises.py`
