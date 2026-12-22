# Binary Search on the Answer

> When the answer is hard to compute but easy to CHECK, guess it — and binary search the guess over its possible range.

## 1. What is this approach?
Instead of searching an array, search the range of possible answers [lo, hi]. For a candidate x, run a
**feasibility check** `can(x)`. If feasibility is monotonic (works for x ⇒ works for x + 1), binary search finds the
smallest feasible x.

## 2. Why was this approach developed?
Optimization problems ("minimum capacity", "minimum speed", "minimize the maximum") often have no direct formula,
but verifying a given value is a simple greedy O(n) pass. Binary search turns O(range · n) trial-and-error into
O(n log range).

## 3. What type of problems require it?
Koko eating bananas, ship packages within D days, split array largest sum, minimum days for bouquets, aggressive
cows, allocate books, sqrt(x), k-th smallest in sorted matrix (on value).

## 4. How to identify it from problem statements?
"Minimum X such that ...", "maximum X such that ...", "minimize the largest/maximum", with large numeric ranges
(up to 10⁹) and an easy check.

## 5. What clues indicate this pattern?
- "minimum speed / capacity / time / days / largest sum"
- "at most H hours", "within D days", "into K parts"
- If you knew the answer, checking it would be a simple greedy loop.

## 6. Brute-force approach
Try x = lo, lo + 1, ... until `can(x)` — O(range · n), too slow when range is 10⁹.

## 7. Optimized approach
1. Define the answer space: lo = smallest possible answer, hi = a value surely feasible.
2. Write `can(x)` (usually greedy O(n)).
3. Prove monotonicity in one sentence.
4. Lower-bound binary search for the first feasible x.

## 8. Alternative approaches
DP (e.g. split array: O(k·n²)), parametric search, priority queues for some scheduling variants.

## 9. Comparison of approaches

| Approach | Time | Comment |
|---|---|---|
| Linear trial | O(R · n) | R = answer range |
| DP | O(k · n²) | general but slow |
| Binary search on answer | O(n log R) | needs monotonic `can` |

## 10. Time complexity
O(cost(can) × log(hi − lo)).

## 11. Space complexity
O(1) usually.

## 12. Python implementation
```python
def min_feasible(lo, hi, can):
    while lo < hi:
        mid = (lo + hi) // 2
        if can(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

def ship_within_days(weights, days):
    def can(cap):
        used, load = 1, 0
        for w in weights:
            if load + w > cap:
                used, load = used + 1, 0
            load += w
        return used <= days
    return min_feasible(max(weights), sum(weights), can)
```

## 13. Detailed dry run
Koko piles [3, 6, 7, 11], h = 8. Range [1, 11].

| lo | hi | mid | hours = Σ ceil(p/mid) | feasible? |
|---|---|---|---|---|
| 1 | 11 | 6 | 1+1+2+2 = 6 | yes → hi = 6 |
| 1 | 6 | 3 | 1+2+3+4 = 10 | no → lo = 4 |
| 4 | 6 | 5 | 1+2+2+3 = 8 | yes → hi = 5 |
| 4 | 5 | 4 | 1+2+2+3 = 8 | yes → hi = 4 |
| 4 | 4 | – | – | answer 4 |

## 14. Edge cases
lo must be a valid lower bound (max(weights), not 0), hi must be feasible, impossible instances (return −1 before
searching), integer division/ceil errors.

## 15. Common mistakes
- Wrong bounds (lo = 0 causes division by zero; lo < max item makes `can` wrong).
- Non-monotonic `can`.
- Searching for "maximum feasible" with the "minimum" template.
- Ceil division: use `(p + k − 1) // k`.

## 16. When NOT to use this approach
When the answer can be computed directly, or when feasibility is not monotonic.

## 17. Interview tips
Say: "If I fix the capacity, checking is a greedy O(n) pass, and a larger capacity can only help — so I'll binary
search the capacity." That sentence demonstrates the whole insight.

## 18. Practice problems
BSR-006, BSR-007, BSR-008, BSR-011, BSR-012, HEP-007.
