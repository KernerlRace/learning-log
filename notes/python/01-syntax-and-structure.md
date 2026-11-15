# Python 1: syntax and structure

## A program runs top to bottom

Python executes lines in order. Using a variable before it is created gives `NameError`.

## Indentation and colons: the most important part

A block (whatever is "inside" `if`, `for`, `def`) is marked by **a 4-space indent**. The line that opens a block ends
with a colon.

```python
def f(nums):                 # colon, a block follows
    total = 0                # inside the function: 4 spaces
    for x in nums:           # colon, the loop block follows
        if x > 0:            # colon, the condition block follows
            total += x       # 12 spaces: inside for and if
    return total             # 4 spaces: inside the function, after the loop
```

Rule: a line belongs to the block it is indented under. Indentation is structure, not decoration. Never mix tabs and
spaces; Tab in VS Code inserts 4 spaces.

| What I see | What it means |
|---|---|
| `IndentationError: expected an indented block` | the line after `:` is not indented |
| `IndentationError: unindent does not match` | the indents in a block do not line up |
| `SyntaxError: expected ':'` | a missing colon |

## Comments and blank lines

```python
# a comment, Python skips it
x = 5  # a comment at the end of a line also works
```

Blank lines do not affect execution.

## Placeholders

- `pass`: "nothing here yet". Needed because a block cannot be empty.
- `...`: also a placeholder. In a LeetCode stub it is where my code goes.

## Variable names

- Letters, digits and `_`; not starting with a digit: `seen`, `max_len`, `nums2`.
- Case matters: `Seen` and `seen` are different names.
- Do not name variables `list`, `set`, `dict`, `sum`, `max`, `min`, `len` or `str`: that hides the built-in
  functions and causes strange errors.
- Style: `snake_case` for variables and functions, `CamelCase` for classes.

## Keywords (cannot be used as names)

`if elif else for while break continue def return class import from as in not and or is None True False try except finally pass with lambda`

## print and return

```python
def a(x):
    print(x * 2)     # shows it on screen, the function returns None

def b(x):
    return x * 2     # hands the value back to the caller
```

LeetCode checks only what is returned. `print` is for debugging.

## How a LeetCode stub is laid out

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # my code: 8 spaces of indentation
        ...
```

- Everything I write goes **inside the method** (8 spaces from the margin).
- `self` is the technical part of the class; I do not need it here.
- `nums` is the input. `-> bool` says the answer is `True` or `False`.
- There is no keyboard input: data arrives as arguments, the answer leaves through `return`.
- The method name and arguments must stay as they are.

## Running outside LeetCode

Save the code in `solution.py` and run `python solution.py` in a terminal. For quick checks, type `python` and enter
lines directly.
