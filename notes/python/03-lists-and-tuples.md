# Python 3: lists and tuples

## List

```python
a = [10, 20, 30]
a[0]        # 10, the first
a[-1]       # 30, the last
a[1:3]      # [20, 30], a slice from index 1 up to 3, not including 3
len(a)      # 3
```

| What I want | How | Speed |
|---|---|---|
| append to the end | `a.append(x)` | fast, O(1) |
| append several | `a.extend([1, 2])` | |
| insert at position `i` | `a.insert(i, x)` | slow, O(n) |
| remove and return the last | `a.pop()` | fast, O(1) |
| remove by index | `a.pop(i)` | O(n) |
| remove by value | `a.remove(x)` | O(n) |
| is `x` in it | `x in a` | **slow, O(n)** |
| index of a value | `a.index(x)` | O(n) |
| how many times it appears | `a.count(x)` | O(n) |
| reverse | `a.reverse()` | |
| copy | `b = a.copy()` or `b = a[:]` | |
| empty list | `a = []` | |
| list of n zeros | `[0] * n` | |

## Sorting (a common mistake)

```python
b = sorted(a)      # a new sorted list, a is unchanged
a.sort()           # sorts a in place and returns None
x = a.sort()       # MISTAKE: x is None
sorted(a, reverse=True)           # descending
sorted(words, key=len)            # by length
sorted(pairs, key=lambda p: p[1]) # by the second element
```

## Iterating

```python
for x in a: ...                      # by value
for i in range(len(a)): ...          # by index
for i, x in enumerate(a): ...        # index and value
```

## List comprehension (a short loop)

```python
squares = [x * x for x in range(5)]       # [0, 1, 4, 9, 16]
evens = [x for x in a if x % 2 == 0]      # even numbers only
```

## Two-dimensional list

```python
grid = [[0] * 3 for _ in range(2)]    # 2 rows of 3 zeros
grid[1][2] = 5                        # row 1, column 2
```

**Trap:** `[[0] * 3] * 2` makes two references to the same row; changing one changes both.

## Trap: `b = a` does not copy

```python
a = [1, 2]
b = a            # b is the very same list
b.append(3)      # a is now [1, 2, 3] too
b = a.copy()     # this is a copy
```

## Tuple

Like a list but **immutable**: `t = (1, 2)`; a single element: `(1,)`. Unpacking: `x, y = t`. A tuple can be a
dictionary key or go into a `set`; a list cannot.

## When lists slow a program down

`x in a` and `a.pop(0)` walk the whole list. If I often ask "is it there", I turn the data into a `set` (see
[dict and set](04-dict-and-set.md)). For a queue, I use `deque` from `collections`.
