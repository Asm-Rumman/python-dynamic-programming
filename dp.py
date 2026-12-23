"""Four classic dynamic programming problems, each with a short explanation."""


def fibonacci(n):
    """n-th Fibonacci number in O(n) time and O(1) space (fib(0)=0, fib(1)=1)."""
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def coin_change(coins, amount):
    """Fewest coins that add up to amount, or -1 if impossible.

    best[x] = 1 + min(best[x - c]) over all coins c <= x.
    """
    if amount < 0:
        raise ValueError("amount must be >= 0")
    INF = float("inf")
    best = [0] + [INF] * amount
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x and best[x - c] + 1 < best[x]:
                best[x] = best[x - c] + 1
    return -1 if best[amount] == INF else best[amount]


def knapsack(weights, values, capacity):
    """Best total value of items (each used at most once) that fit in capacity (0/1 knapsack)."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    best = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for cap in range(capacity, w - 1, -1):  # go downwards so each item is used once
            best[cap] = max(best[cap], best[cap - w] + v)
    return best[capacity]


def lcs(a, b):
    """Longest common subsequence of two strings (returns the subsequence itself)."""
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    # Walk back through the table to rebuild one longest subsequence.
    i, j, out = len(a), len(b), []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))


if __name__ == "__main__":
    print("fibonacci(30) =", fibonacci(30))
    print("coin_change([1, 5, 10, 25], 63) =", coin_change([1, 5, 10, 25], 63))
    print("knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) =", knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7))
    print("lcs('ABCBDAB', 'BDCABA') =", lcs("ABCBDAB", "BDCABA"))
