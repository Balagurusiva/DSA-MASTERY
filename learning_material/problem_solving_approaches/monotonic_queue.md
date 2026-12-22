# Monotonic Queue (Deque)

> A deque that keeps window candidates in monotonic order: the front is always the current max (or min), and dominated elements are discarded forever.

## 1. What is this approach?
A deque of indices with values kept decreasing (for max) or increasing (for min). New elements remove weaker
elements from the back; elements that leave the window are removed from the front.

## 2. Why was this approach developed?
Sliding window max/min recomputed per window is O(n·k). A heap gives O(n log n) but keeps useless elements. The
key observation: an element that is **older and smaller** than a newer element can never be a window max again —
so drop it immediately. That yields O(n).

## 3. What type of problems require it?
Sliding window maximum/minimum, longest subarray with |max − min| ≤ limit, shortest subarray with sum ≥ k (with
negatives), DP optimisations where `dp[i] = best(dp[i−k..i−1]) + cost`.

## 4. How to identify it from problem statements?
A sliding window whose validity or value depends on the **max or min** of the window, or a DP transition that takes
the best of the last k states.

## 5. What clues indicate this pattern?
"maximum of each window of size k", "absolute difference ≤ limit", "jump at most k steps, maximise score",
"shortest subarray with sum at least k" with negatives.

## 6. Brute-force approach
`max(nums[i:i+k])` for every window: O(n·k).

## 7. Optimized approach
For window max:
1. Pop from the back while `nums[back] <= x` (they're dominated).
2. Push i.
3. Pop from the front if it left the window (`front <= i − k`).
4. Front = current max.

## 8. Alternative approaches
Max-heap with lazy deletion (O(n log n)); sparse tables; balanced BST / sorted containers (O(n log k)).

## 9. Comparison of approaches

| Approach | Time | Space |
|---|---|---|
| Recompute | O(n·k) | O(1) |
| Heap + lazy delete | O(n log n) | O(n) |
| Monotonic deque | O(n) | O(k) |

## 10. Time complexity
O(n) amortized: each index enters and leaves the deque once.

## 11. Space complexity
O(k).

## 12. Python implementation
```python
from collections import deque

def max_sliding_window(nums, k):
    dq, out = deque(), []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out
```

## 13. Detailed dry run
nums = [1, 3, −1, −3, 5, 3, 6, 7], k = 3 (deque shows values):

| i | x | deque after | window max |
|---|---|---|---|
| 0 | 1 | [1] | – |
| 1 | 3 | [3] | – |
| 2 | −1 | [3, −1] | 3 |
| 3 | −3 | [3, −1, −3] | 3 |
| 4 | 5 | [5] | 5 |
| 5 | 3 | [5, 3] | 5 |
| 6 | 6 | [6] | 6 |
| 7 | 7 | [7] | 7 |

## 14. Edge cases
k = 1, k = n, duplicates (decide `<` vs `<=`), negative numbers.

## 15. Common mistakes
- Storing values instead of indices (can't tell when they leave the window).
- Expiring from the front before pushing vs after (be consistent).
- Using `list.pop(0)`.

## 16. When NOT to use this approach
Arbitrary range queries (not sliding), or when you need the k-th largest rather than the max (heap/sorted list).

## 17. Interview tips
Explain the domination argument: "if a newer element is larger, the older smaller one will never be the max again
because it also leaves the window first."

## 18. Practice problems
QUE-003, QUE-005, QUE-009, QUE-010.
