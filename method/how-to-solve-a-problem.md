# How to solve a problem

Code is the last step. I write it **after** the problem is solved in words.

## Recipe

1. **Restate the problem in my own words.** What is given? What has to be returned?
2. **Solve an example by hand.** Take a small input, solve it on paper, and write down what I do at each step.
3. **Write the procedure in words.** List the steps (as in [Contains Duplicate](../problems/contains-duplicate.md):
   keep a memory → take items one by one → ask → remember → answer).
4. **Brute force.** What works, even if slowly? What is its complexity ([Big-O](../notes/algorithms/big-o.md))?
5. **What makes it slow?** Usually a repeated "have I seen this?" search. Which structure answers that faster
   ([hash table](../notes/algorithms/hash-table.md))?
6. **Translate into code.** Each step of the procedure becomes a line from my
   [Python vocabulary](../notes/python/README.md).
7. **Run and check.** The examples from the statement first, then edge cases: empty input, one element, all equal.
8. **Complexity.** Write down time and space.
9. **Note.** One concept or one problem: what the key idea was.

## Hint ladder (when stuck)

I do not jump straight to the solution. I go down the ladder until it clicks:

1. Reread the statement and the example.
2. Solve the example by hand, writing down the steps.
3. Ask for one leading question.
4. Ask for a hint about the idea or the data structure.
5. Ask for a skeleton with gaps.
6. Only at the end, look at a finished solution, then close it and rewrite it myself the next day.

## Prompt I use with AI

"Don't give me the solution and don't write code. Ask me one leading question about [problem]."
