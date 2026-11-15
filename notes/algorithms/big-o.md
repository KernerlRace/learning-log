# Big-O

Status: growing

## In two sentences

Big-O describes how an algorithm's running time (or memory) grows as the input size n grows. It counts the order of
growth, not seconds: constants and smaller terms are dropped.

## Main classes

| Notation | Name | Example |
|---|---|---|
| O(1) | constant | `x in set`, `d[k]`, `a.append(x)` |
| O(log n) | logarithmic | binary search |
| O(n) | linear | one loop over an array, `x in list` |
| O(n log n) | linearithmic | sorting (`sorted`) |
| O(n²) | quadratic | a loop inside a loop over the same array |

## How to count

- One loop over n elements: O(n). Two loops one after another: O(n) + O(n) = O(n).
- A loop inside a loop: O(n) × O(n) = O(n²).
- An O(1) operation inside a loop: O(n) in total. `x in list` (O(n)) inside a loop: O(n²) in total.
- Constants are dropped: 3n + 5 → O(n).
- Memory is counted separately: how many extra elements I store.

## Example

[Contains Duplicate](../../problems/contains-duplicate.md) with a `set`: a loop over n elements with O(1) operations
inside, so time O(n). `seen` can grow to n elements, so space O(n). Brute force with two loops: time O(n²), space
O(1). Faster, but costs more memory.

## Related

- [Hash table](hash-table.md)
- [Contains Duplicate](../../problems/contains-duplicate.md)

## Questions to check myself

- How different are O(n) and O(n²) at n = 1,000 and at n = 1,000,000?
- What is the complexity of `x in list` and of `x in set`?
- Why do we drop constants?
