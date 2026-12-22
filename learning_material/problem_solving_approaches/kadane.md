# Kadane's Algorithm

> Track the best subarray that ENDS at each index; a negative running total is never worth carrying forward.

## 1. What is this approach?
Kadane's algorithm finds the maximum-sum contiguous subarray in one pass. For each index it keeps
`cur = best sum of a subarray ending here`, then the global best is the maximum over all `cur`.

## 2. Why was this approach developed?
There are O(n²) subarrays. Kadane observed that the best subarray ending at i is either nums[i] alone, or nums[i]
appended to the best subarray ending at i − 1. That collapses the search to O(n). It is the simplest example of
dynamic programming.

## 3. What type of problems require it?
Maximum subarray sum, maximum product subarray (variant), best time to buy/sell (running minimum variant), maximum
circular subarray, maximum sum rectangle (2D extension).

## 4. How to identify it from problem statements?
"Contiguous subarray" + "maximum/minimum sum (or product)" + negatives allowed.

## 5. What clues indicate this pattern?
- "maximum subarray", "largest sum contiguous"
- Running gain/loss sequences (stock prices as daily differences).
- You need the best *pair* i < j where the value depends on a running quantity.

## 6. Brute-force approach
Every start i, extend end j with a running sum, track maximum: O(n²).

## 7. Optimized approach
```
cur = max(x, cur + x)      # extend or restart
best = max(best, cur)
```
**Why it works:** if `cur + x < x`, then `cur < 0` — a negative prefix only drags down every future subarray, so
start fresh at x.

## 8. Alternative approaches
- Prefix sums: max(prefix[j] − min(prefix[i] for i < j)) — same idea, phrased differently.
- Divide and conquer: O(n log n).

## 9. Comparison of approaches

| Approach | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Divide & conquer | O(n log n) | O(log n) |
| Prefix sum − running min | O(n) | O(1) |
| Kadane | O(n) | O(1) |

## 10. Time complexity
O(n).

## 11. Space complexity
O(1).

## 12. Python implementation
```python
def max_subarray(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best

def max_product(nums):            # variant: track max AND min (negatives flip)
    best = hi = lo = nums[0]
    for x in nums[1:]:
        hi, lo = max(x, hi * x, lo * x), min(x, hi * x, lo * x)
        best = max(best, hi)
    return best
```

## 13. Detailed dry run
nums = [−2, 1, −3, 4, −1, 2, 1, −5, 4]

| x | cur = max(x, cur + x) | best |
|---|---|---|
| −2 | −2 | −2 |
| 1 | 1 (restart) | 1 |
| −3 | −2 | 1 |
| 4 | 4 (restart) | 4 |
| −1 | 3 | 4 |
| 2 | 5 | 5 |
| 1 | 6 | **6** |
| −5 | 1 | 6 |
| 4 | 5 | 6 |

## 14. Edge cases
All negatives (answer = the largest element — initialise with nums[0], not 0), single element.

## 15. Common mistakes
- Initialising `best = 0` (wrong for all-negative arrays).
- Using plain Kadane for products (must track min too).
- Forgetting the subarray must be non-empty.

## 16. When NOT to use this approach
Non-contiguous selections (that's a subsequence → often just "sum of positives" or DP), fixed-length windows
(sliding window), or sum-equals-k problems (prefix sums).

## 17. Interview tips
Explain it as DP: state = best ending at i; transition = extend or restart. Then mention the O(1) space rolling
variable. Know the product variant.

## 18. Practice problems
ARR-002, ARR-004, ARR-010.
