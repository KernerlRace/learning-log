# Contains Duplicate

[LeetCode 217](https://leetcode.com/problems/contains-duplicate/) · easy · solved

Given an array of integers `nums`, return `True` if any value appears at least twice, otherwise `False`.

## Procedure in words

1. Keep a memory of the numbers already seen.
2. Take the numbers one by one.
3. If the number is already in memory: the answer is "yes, a duplicate".
4. Otherwise remember the number.
5. Reached the end with no duplicates: the answer is "no".

## Words → code

| Step | Code |
|---|---|
| memory | `seen = set()` |
| one by one | `for x in nums:` |
| already in memory? → answer "yes" | `if x in seen:` and `return True` on the next line |
| remember | `seen.add(x)` |
| answer "no" after the loop | `return False` |

## Solution

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False
```

## Hand trace for `[1, 2, 3, 1]`

| x | seen before the step | in seen? | action |
|---|---|---|---|
| 1 | {} | no | add 1 |
| 2 | {1} | no | add 2 |
| 3 | {1, 2} | no | add 3 |
| 1 | {1, 2, 3} | **yes** | `return True` |

## Complexity

- Time O(n): one pass, and `set` operations are O(1) on average ([hash table](../notes/algorithms/hash-table.md)).
- Space O(n): `seen` can grow to the size of the array.
- Brute force with two nested loops would be O(n²) in time ([Big-O](../notes/algorithms/big-o.md)).

A `set` beats a `list` here because `x in set` is a hash lookup, while `x in list` walks all n elements; inside the
loop that turns the whole thing into about n² steps.

## Other ways

- One line: `return len(set(nums)) != len(nums)`. Time O(n), space O(n).
- Sort, then compare neighbours. Time O(n log n), less extra memory.

## Mistakes on the first attempt

| What I wrote | What was wrong | Correct |
|---|---|---|
| code at the left margin | no indentation: `IndentationError` | everything inside `def` indented by 8 spaces |
| `x in seen = true` | `in` asks a question, you cannot assign to it | the question goes inside `if` |
| `if yes = return True` | `=` in a condition and an extra word `yes` | `if x in seen:` and `return True` on the next line |
| `return = False` | `return` takes no `=` | `return False` |
| `seen.add(x)` before the check | after that `x` is always in `seen` | ask first, then remember |
| `return False` inside the loop | the function ends on the first number | `return False` only after the loop |

## Review

- [ ] Rewrite from scratch the next day, without hints
- [ ] Rewrite again three days later
- [ ] Explain the complexity out loud

## Questions to check myself

- Why does the order "ask first, then remember" matter?
- Why is `set` better than `list` for this problem?
- What does the function return for an empty array?
