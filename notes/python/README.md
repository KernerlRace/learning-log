# Python vocabulary

A reference I use while solving problems: I describe a step in words first, then look up how it is written here.

1. [Syntax and structure](01-syntax-and-structure.md): indentation, colons, `print` vs `return`, how a LeetCode stub is laid out
2. [Types, operators, strings](02-types-operators-strings.md): numbers, strings, `==` vs `=`, `in`, `and`/`or`/`not`
3. [Lists and tuples](03-lists-and-tuples.md): lists, slices, sorting, traps
4. [Dict and set](04-dict-and-set.md): dictionaries and sets, counting, "have I seen it?"
5. [Control flow](05-control-flow.md): `if`, `for`, `while`, `range`, `enumerate`
6. [Functions, classes, imports, built-ins](06-functions-classes-imports-builtins.md)
7. [Errors decoder](07-errors-decoder.md): what each error means and what to check

See also: [How to solve a problem](../../method/how-to-solve-a-problem.md),
[How I learn to code](../../method/how-i-learn-to-code.md), [problem log](../../problems/README.md).

## Five rules that prevent most beginner mistakes

1. `=` puts a value into a variable, `==` compares. Inside `if` it is always `==` (or `in`).
2. `if`, `else`, `for`, `while`, `def` and `class` lines end with a colon, and the lines below are indented by 4 spaces.
3. `return` hands back the answer and ends the function at once. `print` only shows text and returns nothing.
4. Counting starts at 0: the first element of a list is `a[0]`, the last is `a[-1]`.
5. Read an error from the last line: it says what happened. The line number above says where.
