# Knapsack DP (0/1, Unbounded, Subset Sum)

> Items with a size and a value, a capacity, and a take-or-skip choice per item: index the DP by capacity/sum.

## 1. What is this approach?
`dp[c]` = best value (or "is reachable", or number of ways) using items considered so far with total size c.
- **0/1 knapsack**: each item used at most once → iterate capacity **downwards**.
- **Unbounded knapsack**: unlimited copies → iterate capacity **upwards**.

## 2. Why was this approach developed?
Choosing subsets has 2ⁿ possibilities; but when sizes are small integers, the number of distinct reachable sums is
at most the capacity, so DP over sums runs in O(n · capacity).

## 3. What type of problems require it?
0/1 knapsack, partition equal subset sum, target sum with +/−, last stone weight II, coin change (min coins),
coin change II (combinations), ones and zeroes (2D capacity).

## 4. How to identify it from problem statements?
A set of items, each with a weight/cost, a budget or target sum, and a "use or don't use" decision.

## 5. What clues indicate this pattern?
"subset with sum", "partition into two equal", "assign + or − to reach target", "fewest coins to make amount",
"number of combinations", target ≤ 10⁴.

## 6. Brute-force approach
Try every subset: O(2ⁿ).

## 7. Optimized approach
```
0/1:        for item in items:  for c from CAP down to size: dp[c] = best(dp[c], dp[c - size] + value)
unbounded:  for item in items:  for c from size up to CAP:   dp[c] = best(dp[c], dp[c - size] + value)
```
Why the direction matters: going **down**, `dp[c − size]` still holds the value from *before* this item, so the
item is used at most once. Going **up**, `dp[c − size]` may already include this item, allowing reuse.

Combinations vs permutations: items in the outer loop → combinations (order doesn't matter); capacity in the outer
loop → permutations.

## 8. Alternative approaches
Memoized recursion on (index, remaining), set-of-reachable-sums or bitset shifting (`bits |= bits << x`) for subset
sum, BFS for fewest coins.

## 9. Comparison of approaches

| Approach | Time | Space |
|---|---|---|
| Subsets | O(2ⁿ) | O(n) |
| 2D DP (item, capacity) | O(n·C) | O(n·C) |
| 1D rolling DP | O(n·C) | O(C) |
| Bitset subset sum | O(n·C / 64) | O(C) bits |

## 10. Time complexity
O(n · C) (pseudo-polynomial: depends on the numeric value of C).

## 11. Space complexity
O(C) with the 1D form.

## 12. Python implementation
```python
def can_partition(nums):
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    dp = [True] + [False] * target
    for x in nums:
        for c in range(target, x - 1, -1):    # downward: each number once
            dp[c] = dp[c] or dp[c - x]
    return dp[target]

def coin_change_min(coins, amount):
    INF = amount + 1
    dp = [0] + [INF] * amount
    for coin in coins:
        for c in range(coin, amount + 1):      # upward: unlimited coins
            dp[c] = min(dp[c], dp[c - coin] + 1)
    return dp[amount] if dp[amount] <= amount else -1

def count_combinations(coins, amount):
    dp = [1] + [0] * amount
    for coin in coins:                         # coins outer → combinations
        for c in range(coin, amount + 1):
            dp[c] += dp[c - coin]
    return dp[amount]
```

## 13. Detailed dry run
can_partition([1, 5, 11, 5]): total 22, target 11. Reachable sums (indices where dp is True):
after 1 → {0, 1}; after 5 → {0, 1, 5, 6}; after 11 → {0, 1, 5, 6, 11}; after 5 → {0, 1, 5, 6, 10, 11}.
dp[11] is True → return True ({11} vs {1, 5, 5}).

## 14. Edge cases
Amount 0 (1 way / 0 coins), impossible targets, odd totals, zero-valued items (target sum with zeros doubles ways),
negative targets in target-sum transformation.

## 15. Common mistakes
- Wrong loop direction (0/1 vs unbounded).
- Swapping loops and counting permutations instead of combinations.
- Using greedy for coin change ([1, 3, 4], amount 6).
- Target sum: forgetting to check `(total + target)` is even and non-negative.

## 16. When NOT to use this approach
Huge capacities (10⁹) with few items → meet-in-the-middle or other methods; divisible items → greedy (fractional).

## 17. Interview tips
Translate the story into "items, sizes, capacity, objective" first. Target sum reduces to subset sum:
P − N = target, P + N = total → P = (total + target) / 2.

## 18. Practice problems
DPR-004, DPR-005, DPR-013, DPR-014, DPR-015, BKT-005.
