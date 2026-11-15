# Hash table

Status: growing

## In two sentences

A hash table stores key → value pairs and finds a value by its key almost instantly, without scanning every element.
In Python this is `dict`; `set` works the same way, just without values.

## How it works

1. A number, the hash, is computed from the key (`hash(key)`).
2. The hash picks the slot where the item is stored or looked up.
3. If two keys land in the same slot (a collision), they sit together and are compared one by one. On average this
   is rare.

That is why lookup, insertion and deletion take O(1) on average, unlike a list, where `x in a` scans all n elements.

## Minimal example

```python
seen = set()
for x in nums:
    if x in seen:       # fast: O(1) on average
        return True
    seen.add(x)
return False
```

## When to use it

- "Have I seen this before?": `set` ([Contains Duplicate](../../problems/contains-duplicate.md)).
- "How many times did it appear?": `dict` as a counter.
- "Where was it?": `dict` mapping value → index (Two Sum).
- "Group by some property": `defaultdict(list)` (Group Anagrams).

## Limits

- The key must be immutable and hashable: numbers, strings and tuples work, lists do not.
- It costs memory: the table holds all the data.
- Order is not sorted order (a `dict` keeps insertion order).

## Typical mistakes

- Using a `list` instead of a `set` to check membership, which makes a loop inside a loop (O(n²)).
- `{}` is an empty dict, not a set: write `set()` for an empty set.

## Related

- [Big-O](big-o.md)
- [Python 4: dict and set](../python/04-dict-and-set.md)
- [Contains Duplicate](../../problems/contains-duplicate.md)

## Questions to check myself

- Why is `x in set` faster than `x in list`?
- What is a collision and what does the hash table do about it?
- Why can't a list go into a `set`?
