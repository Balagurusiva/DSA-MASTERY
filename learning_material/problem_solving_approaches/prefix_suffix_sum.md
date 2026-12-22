# Prefix Sum & Suffix Sum

> Pre-compute cumulative totals once so that any range total becomes a subtraction — and subarray conditions become lookups.

## 1. What is this approach?
`prefix[i]` = sum of the first i elements (prefix[0] = 0). Then
`sum(nums[l..r]) = prefix[r+1] − prefix[l]`. A suffix sum is the same from the right. The idea generalises to
products, XOR, counts and 2D grids.

## 2. Why was this approach developed?
Range sums recomputed from scratch cost O(n) each. Overlapping ranges share most of their elements. Prefix sums
pay O(n) once so every range query costs O(1).

## 3. What type of problems require it?
- Many range-sum queries on a static array.
- Subarray sum equals k / divisible by k (with a hash map).
- Balance problems (equal 0s and 1s → treat 0 as −1).
- "Everything except i" (left part × right part).
- Pivot / equilibrium index.

## 4. How to identify it from problem statements?
"Sum of subarray", "range sum", "number of subarrays with sum ...", "left sum equals right sum", or a condition on
a contiguous segment **when the numbers can be negative** (which breaks sliding windows).

## 5. What clues indicate this pattern?
- Contiguous subarray + sum/count/balance condition.
- Negative numbers present.
- Many queries `[l, r]`.
- "Product of array except self".

## 6. Brute-force approach
For every (l, r), sum the elements: O(n²) with a running sum, O(n³) naively.

## 7. Optimized approach
**Prefix + hash map** (the most important variant): a subarray (i, j] has sum k iff
`prefix[j] − prefix[i] = k`, i.e. `prefix[i] = prefix[j] − k`. Scanning j left to right, count how many earlier
prefixes equal `prefix[j] − k`. It's Two Sum on prefix sums.

## 8. Alternative approaches
- Sliding window — only if all numbers are positive.
- Fenwick / segment tree — if the array is updated between queries.
- Difference array — the inverse: many range updates, then one read.

## 9. Comparison of approaches

| Approach | Time | Works with negatives? | Updates? |
|---|---|---|---|
| Brute force | O(n²) | yes | yes |
| Sliding window | O(n) | **no** | – |
| Prefix sum (+ hash map) | O(n) | yes | no |
| Fenwick tree | O(log n) per op | yes | yes |

## 10. Time complexity
O(n) to build; O(1) per range query; O(n) for the prefix + hash map counting pass.

## 11. Space complexity
O(n) for the prefix array or hash map (O(1) for the "running prefix + total" trick, e.g. pivot index).

## 12. Python implementation
```python
from itertools import accumulate
from collections import defaultdict

prefix = [0] + list(accumulate(nums))        # prefix[i] = sum(nums[:i])
range_sum = lambda l, r: prefix[r + 1] - prefix[l]

def count_subarrays_with_sum(nums, k):
    seen = defaultdict(int)
    seen[0] = 1                  # the empty prefix
    running = count = 0
    for x in nums:
        running += x
        count += seen[running - k]
        seen[running] += 1
    return count
```

## 13. Detailed dry run
nums = [1, 2, 3], k = 3:

| x | running | need = running − 3 | seen before | count |
|---|---|---|---|---|
| 1 | 1 | −2 | {0:1} | 0 |
| 2 | 3 | 0 | {0:1, 1:1} | 1 ([1,2]) |
| 3 | 6 | 3 | {0:1, 1:1, 3:1} | 2 ([3]) |

## 14. Edge cases
Subarray starting at index 0 (needs `seen[0] = 1`), k = 0, all negative values, off-by-one between prefix and
nums indexes.

## 15. Common mistakes
- Forgetting the initial `{0: 1}`.
- Updating the map before querying (counts the empty subarray).
- For "longest" variants, storing the latest index instead of the FIRST index.
- Mixing inclusive/exclusive indices.

## 16. When NOT to use this approach
- Array changes between queries (use Fenwick/segment tree).
- All positive and you need min/max window length → sliding window is simpler with O(1) space.

## 17. Interview tips
Explain the identity `sum(l..r) = P[r+1] − P[l]` with a quick diagram. For counting problems, say "this is Two Sum
on prefix sums" — it shows you see the connection.

## 18. Practice problems
ARR-001, ARR-003, ARR-005, ARR-008, HSH-010, HSH-011, SLW-012, TWP-007.
