# Recursion

> Solve a problem by solving smaller instances of the same problem. Define the contract, handle the base case, and trust the recursive call.

## 1. What is this approach?
A function that calls itself on smaller inputs until reaching a base case. Every recursive solution has: a
**contract** (what the function returns for an input), **base case(s)**, and a **recursive case** that combines
results of smaller calls.

## 2. Why was this approach developed?
Many structures are self-similar — trees, nested lists, expressions, subsets. Recursion lets code mirror that
structure directly, and it is the foundation of divide and conquer, backtracking, tree/graph DFS and DP.

## 3. What type of problems require it?
Tree and graph traversal, nested data, divide and conquer (merge sort, fast power), generation problems, games
(minimax), and as the first step of any DP solution.

## 4. How to identify it from problem statements?
The problem contains a smaller copy of itself: "the answer for n depends on the answer for n − 1 / n/2 / the
subtrees / the rest of the string".

## 5. What clues indicate this pattern?
Trees, nested brackets/lists, "all ways", "for each choice ... recursively", definitions like F(n) = F(n−1) + ...

## 6. Brute-force approach
Plain recursion often IS the brute force (exponential when subproblems repeat).

## 7. Optimized approach
- **Memoize** repeated subproblems → DP (`@functools.cache`).
- **Halve** instead of decrement (fast power: O(n) → O(log n)).
- **Avoid copying** (pass indices instead of slices).
- **Tail work**: pass accumulators down instead of combining up.

## 8. Alternative approaches
Iteration with an explicit stack (avoids recursion limits); bottom-up DP; closed-form math.

## 9. Comparison of approaches

| Version | Time (Fibonacci) | Space |
|---|---|---|
| Naive recursion | O(2ⁿ) | O(n) |
| Memoized recursion | O(n) | O(n) |
| Iterative | O(n) | O(1) |

## 10. Time complexity
(number of calls) × (work per call); use recursion trees or the Master Theorem (see *Recursion Complexity*).

## 11. Space complexity
O(max depth) for the call stack + any memo table.

## 12. Python implementation
```python
from functools import cache
import sys
sys.setrecursionlimit(10_000)          # default ~1000; raise for deep recursion

def power(x, n):                       # T(n) = T(n/2) + O(1) → O(log n)
    if n == 0:
        return 1
    half = power(x, n // 2)
    return half * half * (x if n % 2 else 1)

@cache
def ways(n):                           # memoized recursion
    if n <= 1:
        return 1
    return ways(n - 1) + ways(n - 2)

def flatten(nested):                   # recursion over self-similar data
    out = []
    for item in nested:
        out.extend(flatten(item)) if isinstance(item, list) else out.append(item)
    return out
```

## 13. Detailed dry run
power(2, 5): power(2,2) → power(2,1) → power(2,0) = 1 → 1·1·2 = 2 → 2·2·1 = 4 → 4·4·2 = 32. Four calls instead
of five multiplications — the gap grows to 30 vs 10⁹ for n = 10⁹.

## 14. Edge cases
Base cases for n = 0 and n = 1, negative inputs, very deep recursion (Python limit), mutable default arguments.

## 15. Common mistakes
- Missing or wrong base case → infinite recursion.
- Calling the same subproblem twice (`f(n//2) * f(n//2)`).
- Slicing lists in each call (hidden O(n)).
- Not trusting the recursion and trying to trace every level mentally.
- `@cache` on functions with unhashable arguments (lists).

## 16. When NOT to use this approach
Very deep linear recursion in Python (10⁵ levels) — use iteration. When a simple loop is clearer.

## 17. Interview tips
State the contract in one sentence before coding: "dfs(node) returns the height of the subtree rooted at node."
Then base case, then recursive case. Mention stack depth in the space complexity.

## 18. Practice problems
REC-001 to REC-010, TRE-001, TRE-002, TRE-003.
