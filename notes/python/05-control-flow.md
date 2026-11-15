# Python 5: control flow

## Conditions

```python
if x > 0:
    print("positive")
elif x == 0:
    print("zero")
else:
    print("negative")
```

- `if` is followed by a **question** (something that gives `True`/`False`), then a colon; the action goes on the next
  line, indented.
- `elif` means "else if", `else` means "otherwise". `else` is not needed after an `if` that returns: just continue
  below.
- What counts as false: `0`, `""`, `[]`, `{}`, `set()`, `None`, `False`. Everything else is true, so `if nums:` means
  "the list is not empty".
- Short form: `ans = "yes" if x > 0 else "no"`.

## for loop: "for each"

```python
for x in nums:                  # x takes each element in turn
    ...
for i in range(5):              # 0, 1, 2, 3, 4
for i in range(2, 5):           # 2, 3, 4
for i in range(5, 0, -1):       # 5, 4, 3, 2, 1
for i, x in enumerate(nums):    # i is the index, x the value
for a, b in zip(list1, list2):  # two lists side by side
```

Rule: in `for x in ...`, `x` is the element itself, not its index.

## while loop: "while it holds"

```python
n = 10
while n > 0:
    n -= 1          # without this the loop never ends
```

## break and continue

- `break`: leave the loop entirely.
- `continue`: skip the rest of this step and go to the next one.

## What runs when (important for return)

```python
for x in nums:
    if x in seen:
        return True     # found: the function ends, the loop stops
    seen.add(x)         # runs on every step that did not return
return False            # at the level of for: after the loop has gone through the WHOLE array
```

`return` inside a loop ends the function immediately. "Nothing found" can only be answered **after the loop**.

## Nested loops and complexity

A loop inside a loop: n × n steps, that is O(n²). See [Big-O](../algorithms/big-o.md).
