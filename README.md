# Python Dynamic Programming

Four classic dynamic programming problems in plain Python, each with a short docstring that explains the recurrence: Fibonacci, coin change, 0/1 knapsack and longest common subsequence.

> A small learning demo.

## What is inside

| Function | Problem | Time |
|---|---|---|
| <code>fibonacci(n)</code> | n-th Fibonacci number | O(n) time, O(1) space |
| <code>coin_change(coins, amount)</code> | fewest coins for an amount, or -1 | O(amount x coins) |
| <code>knapsack(weights, values, capacity)</code> | best value, each item used once | O(items x capacity) |
| <code>lcs(a, b)</code> | longest common subsequence (returns the text) | O(len(a) x len(b)) |

## Usage

~~~bash
python3 dp.py
~~~

Prints four lines: <code>fibonacci(30) = 832040</code>, the coin count for 63 (6), the knapsack value (9) and the LCS of the two example strings.

## Tests

~~~bash
python3 -m unittest -v
~~~

6 tests. Besides fixed examples, the knapsack is compared with a brute-force check, and the LCS result is verified to be a subsequence of both inputs. One coin test (coins 1, 3, 4 for amount 6) shows why a greedy approach is wrong.

## Limitations

- Written for clarity, not for huge inputs: the tables use O(n x m) memory.
- <code>lcs</code> returns one longest subsequence; several may exist.
