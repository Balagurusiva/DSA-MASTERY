# Dynamic Programming: 1D & State Machines

> When a recursive solution recomputes the same subproblems, store each answer once; define the state, the recurrence, the base case, and the order.

## 1. What is this approach?
Dynamic programming (DP) = recursion + remembering. A problem is DP-shaped when it has:
- **Optimal substructure**: the answer is built from answers to smaller versions of the same problem.
- **Overlapping subproblems**: the same smaller versions are needed many times.

1D DP has one changing parameter (an index or an amount): `dp[i]` = answer for the prefix ending at / starting at i.
**State machine DP** adds a small "mode" dimension (holding/not holding stock, cooldown) on top of the index.

## 2. Why was this approach developed?
Naive recursion for Fibonacci-style recurrences is O(2ⁿ) because identical calls repeat. Caching makes each state
computed once: O(states × transitions).

## 3. What type of problems require it?
Climbing stairs, house robber (linear and circular), decode ways, word break, longest increasing subsequence,
maximum product subarray, stock trading with cooldown/fees/transactions.

## 4. How to identify it from problem statements?
- "Number of ways to ..."
- "Minimum/maximum cost/score to reach the end"
- "Is it possible to ..." with choices at each step
- Each decision depends only on a small amount of past information.

## 5. What clues indicate this pattern?
Choices at each index (take/skip, 1 step/2 steps), constraints n ≤ 10⁴–10⁵ that rule out exponential search, and
greedy counter-examples (picking the biggest house first fails).

## 6. Brute-force approach
Recursively try every choice sequence: O(2ⁿ) or worse.

## 7. Optimized approach
The **DP recipe** (say it out loud in interviews):
1. **State**: what does `dp[i]` mean, in one sentence?
2. **Transition**: how is `dp[i]` computed from smaller states? (consider the last decision)
3. **Base cases**: smallest inputs.
4. **Order**: compute states so dependencies are ready (left → right).
5. **Answer**: which state (dp[n], max(dp), ...)?
6. **Space**: if dp[i] only needs dp[i−1], dp[i−2], keep two variables.

House robber: `dp[i] = max(dp[i−1], dp[i−2] + nums[i])` — either skip house i or rob it.

State machine (stock with cooldown): states `hold`, `sold`, `rest`:
```
hold' = max(hold, rest − price)
sold' = hold + price
rest' = max(rest, sold)
```

## 8. Alternative approaches
- **Top-down memoization** (`@lru_cache`): write the recursion, cache it. Easier to derive.
- **Bottom-up tabulation**: iterative, no recursion limit, enables space optimisation.
- LIS also has an O(n log n) patience-sorting solution with binary search.

## 9. Comparison of approaches

| Approach | Time | Space | Notes |
|---|---|---|---|
| Plain recursion | O(2ⁿ) | O(n) | recomputes subproblems |
| Memoization | O(n) states × transitions | O(n) + stack | natural to derive |
| Tabulation | same | O(n) | no recursion depth issues |
| Rolling variables | same | O(1) | when only last k states are needed |

## 10. Time complexity
O(number of states × work per transition). Climbing stairs O(n); LIS O(n²) DP or O(n log n); word break O(n² )
substring checks.

## 11. Space complexity
O(n) table, often reducible to O(1).

## 12. Python implementation
```python
from functools import lru_cache

def rob(nums):                       # bottom-up, O(1) space
    prev2 = prev1 = 0                # dp[i-2], dp[i-1]
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1

def num_decodings(s):                # top-down
    @lru_cache(maxsize=None)
    def ways(i):
        if i == len(s):
            return 1
        if s[i] == '0':
            return 0
        total = ways(i + 1)
        if i + 1 < len(s) and int(s[i:i + 2]) <= 26:
            total += ways(i + 2)
        return total
    return ways(0)

def max_profit_cooldown(prices):     # state machine
    hold, sold, rest = float('-inf'), 0, 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)
```

## 13. Detailed dry run
rob([2, 7, 9, 3, 1]):

| x | prev2 | prev1 (best so far) |
|---|---|---|
| start | 0 | 0 |
| 2 | 0 | 2 |
| 7 | 2 | 7 |
| 9 | 7 | 11 (2 + 9) |
| 3 | 11 | 11 (max(11, 7 + 3)) |
| 1 | 11 | 12 (11 + 1) |

Answer 12 = 2 + 9 + 1.

## 14. Edge cases
Empty input, single element, leading zeros ("06" decodes to 0 ways), circular arrays (run twice: exclude first or
exclude last), all negative values.

## 15. Common mistakes
- Vague state definition ("dp[i] is the answer") — say precisely: "best loot from houses 0..i".
- Off-by-one between "first i items" (size n + 1) and "ending at index i" (size n).
- Updating rolling variables in the wrong order (use tuple assignment).
- Hitting Python's recursion limit with memoization on n = 10⁵ (use bottom-up).

## 16. When NOT to use this approach
No overlapping subproblems (plain divide and conquer), a provably correct greedy exists (jump game), or the state
space is too large (bitmask over 40 items).

## 17. Interview tips
Start with the recursive brute force, point out the repeated calls, add memoization, then convert to bottom-up and
compress space. Interviewers value seeing that progression.

## 18. Practice problems
DPR-001, DPR-002, DPR-003, DPR-006, DPR-007, DPR-008, DPR-018, ARR-010, ARR-004, GRD-002.
