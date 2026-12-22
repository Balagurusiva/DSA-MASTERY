# Recursion Complexity

> Analyze recursive algorithms with recursion trees, recurrences and the Master Theorem.

## Two questions for every recursive function

1. **How many calls happen in total?** (size of the recursion tree)
2. **How much work does each call do, excluding its recursive calls?**

Total time ≈ Σ (work per call over all calls). Space ≈ **maximum recursion depth** × space per frame (+ any memo).

## Recursion tree method

```
fib(5)                          each call makes 2 calls → ~2ⁿ calls
├── fib(4)                      work per call O(1)
│   ├── fib(3) ...              total O(2ⁿ) time, depth n → O(n) space
│   └── fib(2) ...
└── fib(3) ...
```

Merge sort: 2 calls on halves, O(n) merge per level, log n levels → **O(n log n)**.

## Common recurrences — memorize these

| Recurrence | Solution | Example |
|---|---|---|
| T(n) = T(n−1) + O(1) | O(n) | factorial, linked list recursion |
| T(n) = T(n−1) + O(n) | O(n²) | naive selection sort recursion |
| T(n) = T(n/2) + O(1) | O(log n) | binary search, fast power |
| T(n) = T(n/2) + O(n) | O(n) | quickselect (average) |
| T(n) = 2T(n/2) + O(1) | O(n) | tree traversal (balanced) |
| T(n) = 2T(n/2) + O(n) | O(n log n) | merge sort |
| T(n) = 2T(n−1) + O(1) | O(2ⁿ) | naive Fibonacci, Tower of Hanoi |
| T(n) = n·T(n−1) | O(n!) | permutations |

## The Master Theorem (for T(n) = a·T(n/b) + O(n^d))

Compare d with log_b(a):

| Case | Result |
|---|---|
| d > log_b a | O(n^d) — work at the root dominates |
| d = log_b a | O(n^d · log n) — every level does equal work |
| d < log_b a | O(n^(log_b a)) — leaves dominate |

Merge sort: a=2, b=2, d=1 → log₂2 = 1 = d → O(n log n). Binary search: a=1, b=2, d=0 → log₂1 = 0 = d → O(log n).

## Memoization changes everything

With memoization, total time = **(number of distinct states) × (work per state)**.
Fibonacci memoized: n states × O(1) = O(n). LCS: m·n states × O(1) = O(m·n). This formula is how you analyze every DP.

## Backtracking complexity

Estimate as (number of leaves/solutions) × (cost to build each). Subsets: 2ⁿ × O(n). Permutations: n! × O(n).
Pruning improves practical speed but rarely the worst-case bound.

## Space: the hidden cost

- Recursion depth n uses O(n) stack even if you allocate nothing.
- Python's default recursion limit is ~1000 → deep recursion (e.g. a 10⁵-node skewed tree) crashes. Use
  `sys.setrecursionlimit` or convert to an explicit stack.

## Common mistakes

- Treating a recursive call as O(1).
- Forgetting slicing (`nums[1:]`) costs O(n) per call — turns O(n) recursion into O(n²).
- Ignoring stack space.
