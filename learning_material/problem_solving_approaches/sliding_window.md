# Sliding Window (Fixed & Variable)

> Maintain a contiguous window and update its summary incrementally as it slides — each element enters and leaves once.

## 1. What is this approach?
A window `[l, r]` over an array/string with a summary (sum, counts, distinct count). **Fixed** windows have size k
(add one, remove one). **Variable** windows grow r and shrink l to maintain a validity condition.

## 2. Why was this approach developed?
Adjacent subarrays overlap almost entirely. Recomputing each from scratch wastes that overlap. The window reuses
the summary, and because l and r only move forward, total work is O(n) (amortized).

## 3. What type of problems require it?
Max/min sum of size k, longest substring without repeats, smallest subarray with sum ≥ target, at most K
distinct, anagram/permutation search, minimum window substring.

## 4. How to identify it from problem statements?
"contiguous subarray/substring" + "longest/shortest/maximum/count" + a condition that is **monotonic**: if a window
is invalid, every window containing it is invalid too (or vice versa).

## 5. What clues indicate this pattern?
- "substring", "subarray", "consecutive"
- "of size k" (fixed) or "longest/shortest such that" (variable)
- "at most K distinct", "without repeating", "contains all characters of"
- **all positive** numbers for sum conditions

## 6. Brute-force approach
All O(n²) windows, each checked in O(1)–O(n).

## 7. Optimized approach
**Variable-window template** (longest valid):
```
for r in range(n):
    add(a[r])
    while window invalid:
        remove(a[l]); l += 1
    best = max(best, r - l + 1)
```
**Shortest valid**: shrink *while valid*, recording the length before each shrink.

## 8. Alternative approaches
- Prefix sums + hash map — when values can be negative.
- Monotonic deque — when validity depends on window max/min.
- atMost(K) − atMost(K−1) — for "exactly K" counting.

## 9. Comparison of approaches

| Approach | Time | When |
|---|---|---|
| All windows | O(n²) | baseline |
| Fixed window | O(n) | size given |
| Variable window | O(n) | monotonic validity |
| Prefix + hash | O(n) | sums with negatives |
| Deque window | O(n) | window max/min |

## 10. Time complexity
O(n) — each index is added once and removed at most once (amortized).

## 11. Space complexity
O(1) for sums; O(k) for character/value counts.

## 12. Python implementation
```python
from collections import defaultdict

def longest_without_repeat(s):
    last, l, best = {}, 0, 0
    for r, ch in enumerate(s):
        if ch in last and last[ch] >= l:
            l = last[ch] + 1
        last[ch] = r
        best = max(best, r - l + 1)
    return best

def max_sum_k(nums, k):                    # fixed window
    window = best = sum(nums[:k])
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best

def at_most_k_distinct(nums, k):
    counts, l, best = defaultdict(int), 0, 0
    for r, x in enumerate(nums):
        counts[x] += 1
        while len(counts) > k:
            counts[nums[l]] -= 1
            if counts[nums[l]] == 0:
                del counts[nums[l]]
            l += 1
        best = max(best, r - l + 1)
    return best
```

## 13. Detailed dry run
Longest without repeat, s = "abcabcbb":

| r | ch | l after | window | best |
|---|---|---|---|---|
| 0 | a | 0 | a | 1 |
| 1 | b | 0 | ab | 2 |
| 2 | c | 0 | abc | 3 |
| 3 | a | 1 | bca | 3 |
| 4 | b | 2 | cab | 3 |
| 5 | c | 3 | abc | 3 |
| 6 | b | 5 | cb | 3 |
| 7 | b | 7 | b | 3 |

## 14. Edge cases
Empty input, k > n, k = 0, all identical elements, stale indices (`"abba"`).

## 15. Common mistakes
- Using a window for sums with negative numbers.
- Not deleting zero-count keys (distinct count stays wrong).
- Updating the answer at the wrong moment (before vs after shrinking).
- Moving l backwards with the last-index trick.

## 16. When NOT to use this approach
Non-contiguous selections (subsequences), negative values with sum conditions, or "exactly K" without the
atMost trick.

## 17. Interview tips
State the invariant ("the window never contains a duplicate") and the amortized O(n) argument. Write the template
skeleton first, then fill in add/remove/valid.

## 18. Practice problems
SLW-001 to SLW-012, QUE-003, QUE-009.
