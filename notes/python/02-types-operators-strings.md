# Python 2: types, operators, strings

## Basic types

| Type | Example | What it is |
|---|---|---|
| `int` | `5`, `-3`, `0` | integer |
| `float` | `3.14`, `0.5` | number with a decimal point |
| `str` | `"abc"`, `'a'` | string |
| `bool` | `True`, `False` | yes or no |
| `None` | `None` | "nothing" |
| `list` | `[1, 2, 3]` | list |
| `tuple` | `(1, 2)` | tuple |
| `dict` | `{"a": 1}` | dictionary |
| `set` | `{1, 2, 3}` | set |

`type(x)` shows the type. Conversions: `int("5")` → 5, `str(5)` → `"5"`, `float("2.5")`, `bool(0)` → `False`,
`list("abc")` → `['a', 'b', 'c']`.

## Assignment

```python
x = 5            # put 5 into x
x = x + 1        # now 6
x += 1           # the same, shorter: 7
a, b = 1, 2      # two variables at once
a, b = b, a      # swap
```

## Arithmetic

| What I want | How |
|---|---|
| add, subtract, multiply | `+  -  *` |
| true division (always a float) | `/`, `7 / 2` → `3.5` |
| floor division | `//`, `7 // 2` → `3` |
| remainder | `%`, `7 % 2` → `1` (even: `x % 2 == 0`) |
| power | `**`, `2 ** 10` → `1024` |
| absolute value | `abs(-5)` → `5` |
| infinity | `float("inf")` |

## Comparisons (give `True` or `False`)

`==` equal, `!=` not equal, `<  >  <=  >=`. They chain: `0 < x < 10`.

**Do not mix up:** `x = 5` stores, `x == 5` asks.

## Logic

- `a and b`: both true. `a or b`: at least one true. `not a`: the opposite.
- `x in seen` / `x not in seen`: "is `x` inside" (a list, set, dict or string).
- `x is None` / `x is not None`: the check for "nothing" (use `is` for `None`, not `==`).

## Strings

```python
s = "hello"
len(s)             # 5
s[0]               # 'h', the first character
s[-1]              # 'o', the last
s[1:3]             # 'el', characters from index 1 up to 3, not including 3
s[::-1]            # 'olleh', reversed
s + " world"       # concatenate
s * 2              # 'hellohello'
"ell" in s         # True
```

| What I want | How |
|---|---|
| lower / upper case | `s.lower()`, `s.upper()` |
| strip spaces at the ends | `s.strip()` |
| split into words | `"a b c".split()` → `['a', 'b', 'c']` |
| split on a character | `"a,b".split(",")` |
| join a list into a string | `"-".join(["a", "b"])` → `'a-b'` |
| replace | `s.replace("l", "L")` |
| starts / ends with | `s.startswith("he")`, `s.endswith("lo")` |
| count a character | `s.count("l")` |
| insert values | `f"x = {x}"` |
| sort the letters | `sorted("cab")` → `['a', 'b', 'c']`; back to a string: `"".join(sorted("cab"))` |

**Strings are immutable:** `s[0] = "H"` raises `TypeError`. Changing a string means building a new one.
