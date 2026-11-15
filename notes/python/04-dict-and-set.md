# Python 4: dict and set

Both are built on a [hash table](../algorithms/hash-table.md): they answer "is it there?" almost instantly (O(1) on
average), unlike a list.

## Set: a box without duplicates

```python
seen = set()          # empty set (not {}, that is a dict!)
s = {1, 2, 3}         # with elements
seen.add(5)           # add
5 in seen             # True, is it there
seen.remove(5)        # remove (KeyError if missing)
seen.discard(5)       # remove (no error if missing)
len(seen)             # number of elements
set([1, 1, 2])        # {1, 2}: duplicates are gone
```

- A set has no order and no indexes (`s[0]` does not work).
- Elements must be immutable: numbers, strings and tuples are fine, lists are not.

Set operations:

| What I want | How |
|---|---|
| union | `a \| b` |
| intersection | `a & b` |
| difference | `a - b` |
| subset | `a <= b` |

**When to use a set:** "have I seen it?", removing duplicates, fast membership checks. This is the core of
[Contains Duplicate](../../problems/contains-duplicate.md).

## Dict: a value by its key

```python
d = {}                         # empty dict
d = {"apple": 3, "pear": 5}
d["apple"]                     # 3, read (KeyError if the key is missing)
d["kiwi"] = 7                  # write or overwrite
d.get("kiwi", 0)               # 7; if the key is missing, returns 0 instead of an error
"apple" in d                   # True: checks the key
del d["apple"]                 # delete
len(d)                         # number of keys
```

Iterating:

```python
for k in d: ...                    # keys
for v in d.values(): ...           # values
for k, v in d.items(): ...         # pairs
```

## Counting: the most common pattern

```python
count = {}
for x in nums:
    count[x] = count.get(x, 0) + 1     # how many times x appeared
```

The same thing ready-made: `from collections import Counter` → `Counter(nums)`.

A dict with default values: `from collections import defaultdict` → `d = defaultdict(list)`; `d[key].append(x)`
creates the empty list itself. This is the core of Group Anagrams.

Value → index: `seen[value] = index` is the core of Two Sum.

## Which one to pick

| Task | Use |
|---|---|
| "did it appear?" | `set` |
| "how many times?" | `dict` (or `Counter`) |
| "where did it appear?" (index) | `dict`: value → index |
| "group by a property" | `defaultdict(list)` |
