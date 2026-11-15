# Python 6: functions, classes, imports, built-ins

## Functions

```python
def add(a, b):          # def name(parameters):
    return a + b        # return hands back the result

add(2, 3)               # 5
```

- Without `return`, a function returns `None`.
- Default parameter: `def f(x, k=2)`.
- Several values can be returned: `return a, b` (a tuple), received with `x, y = f()`.
- Variables created inside a function live only inside it.

## Classes (the LeetCode frame)

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        ...
```

On LeetCode the class is just a frame; the code goes inside the method.

## Type hints in the signature

`nums: list[int]` means "a list of integers", `-> bool` means "returns a bool". Python does not enforce them; they
are hints for people and the editor (and for checkers like mypy).

## Imports

```python
from collections import Counter, defaultdict, deque
import math
import heapq
```

- `Counter(nums)`: counting.
- `defaultdict(list)`: a dict that creates missing values.
- `deque()`: a fast queue (`append`, `popleft`).
- `heapq`: a heap (`heappush`, `heappop`), needed for "top k" problems.
- `math.sqrt(x)`, `math.inf`.

## Built-in functions (no import needed)

| What I want | Function |
|---|---|
| length | `len(a)` |
| sum | `sum(a)` |
| min, max | `min(a)`, `max(a)` (for an empty one: `max(a, default=0)`) |
| sort | `sorted(a)` |
| reverse order | `reversed(a)` |
| a range of numbers | `range(n)` |
| index + value | `enumerate(a)` |
| two lists together | `zip(a, b)` |
| "at least one is true" | `any(x > 0 for x in a)` |
| "all are true" | `all(x > 0 for x in a)` |
| absolute value | `abs(x)` |
| quotient and remainder | `divmod(7, 2)` → `(3, 1)` |
| round | `round(2.567, 1)` |
| character code / character | `ord("a")` → 97, `chr(97)` → `'a'` |
| print (for debugging) | `print(x)` |

## A one-line duplicate check (another way to solve Contains Duplicate)

`len(set(nums)) != len(nums)`: if the set is smaller than the list, there were duplicates.
