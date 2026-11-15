# Python 7: errors decoder

## How to read an error

```
Traceback (most recent call last):
  File "solution.py", line 6, in containsDuplicate
    if x in seen
                ^
SyntaxError: expected ':'
```

1. **The last line:** which error it is and what is wrong.
2. **The line above it (`line 6`):** where.
3. The rest can wait.

## Python errors

| Message | Meaning | What to check |
|---|---|---|
| `SyntaxError: invalid syntax` | Python could not parse it | `=` instead of `==` in `if`, `return = x`, extra words, an unclosed bracket |
| `SyntaxError: expected ':'` | missing colon | after `if/else/for/while/def/class` |
| `IndentationError: expected an indented block` | no indent after `:` | indent the line by 4 spaces |
| `IndentationError: unindent does not match` | indents do not line up | align the block |
| `NameError: name 'x' is not defined` | no such variable | a typo, or used before it was created |
| `TypeError: unsupported operand type(s) for +` | adding incompatible things | `5 + "a"`: convert, e.g. `str(5)` |
| `TypeError: 'NoneType' object is not subscriptable` | got `None` instead of a value | a missing `return`, or the result of `a.sort()` was used |
| `IndexError: list index out of range` | the index does not exist | `a[len(a)]`, an empty list, an off-by-one in a loop |
| `KeyError: 'k'` | the key is not in the dict | use `d.get(k)` or check `k in d` |
| `AttributeError: 'list' object has no attribute 'add'` | this type has no such method | lists have `append`, sets have `add` |
| `ValueError: invalid literal for int()` | the string is not a number | `int("abc")` |
| `ZeroDivisionError` | division by zero | check the divisor |
| `RecursionError` | recursion never stops | a missing base case |

## LeetCode verdicts

| Verdict | Meaning | What to do |
|---|---|---|
| Accepted | all tests passed | write the complexity into the note |
| Wrong Answer | wrong on some test | LeetCode shows the input and my output: trace it by hand |
| Runtime Error | the code crashed | read the error in the table above |
| Time Limit Exceeded | too slow | probably a loop inside a loop: think `set` or `dict` |
| Compile Error / SyntaxError | the code does not run | colons, indentation |

## How to find a bug

1. Trace the code **by hand** on the smallest example, writing down the variables at each step (as in
   [Contains Duplicate](../../problems/contains-duplicate.md)).
2. Put `print(x, seen)` inside the loop to see what the variables actually hold.
3. Check edge cases: empty array, one element, all elements equal.
4. Only then ask for a hint, and only as a question: "ask me a leading question, don't give me the solution".
