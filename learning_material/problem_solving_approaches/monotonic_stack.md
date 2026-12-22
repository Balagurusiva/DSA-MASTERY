# Monotonic Stack

> Keep a stack of "unresolved" indices in increasing or decreasing order; each new element resolves (pops) everything it beats.

## 1. What is this approach?
A stack whose values are kept monotonic (all increasing or all decreasing). When a new element would break the
order, pop elements until order is restored — and at that moment, you have learned something about each popped
element (e.g. its next greater element is the new one).

## 2. Why was this approach developed?
"For each element, find the next/previous greater/smaller" by scanning is O(n²). The stack remembers exactly the
elements still waiting for an answer, so each element is pushed and popped once: O(n).

## 3. What type of problems require it?
Next greater element, daily temperatures, stock span, largest rectangle in histogram, trapping rain water (stack
variant), remove k digits, sum of subarray minimums, car fleet.

## 4. How to identify it from problem statements?
"next/previous greater/smaller", "how many days until", "span", "nearest larger to the left/right", "how far can
this bar extend", or a lexicographically smallest result after deletions.

## 5. What clues indicate this pattern?
- For each element you need the first element to the right/left that is bigger/smaller.
- Contribution counting: "for how many subarrays is this the min/max?"
- Histogram / bars / heights.

## 6. Brute-force approach
For each i, scan right until a greater element: O(n²).

## 7. Optimized approach
| Want | Stack order (bottom → top) | Pop while |
|---|---|---|
| next GREATER | decreasing | `a[top] < a[i]` |
| next SMALLER | increasing | `a[top] > a[i]` |
When popping index j because of i, **i is j's answer**. After popping, the new top is the *previous*
greater/smaller of i.

## 8. Alternative approaches
Brute force; segment trees for range max queries; two passes with precomputed arrays (trapping water).

## 9. Comparison of approaches

| Approach | Time | Space |
|---|---|---|
| Scan for each element | O(n²) | O(1) |
| Monotonic stack | O(n) | O(n) |
| Sparse table / segment tree | O(n log n) | O(n log n) |

## 10. Time complexity
O(n) amortized — every index is pushed once and popped at most once.

## 11. Space complexity
O(n).

## 12. Python implementation
```python
def next_greater(nums):
    ans = [-1] * len(nums)
    stack = []                       # indices, values decreasing
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x
        stack.append(i)
    return ans

def largest_rectangle(heights):
    stack, best = [], 0              # indices, heights increasing
    for i, h in enumerate(heights + [0]):        # sentinel flushes the stack
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            left = stack[-1] + 1 if stack else 0
            best = max(best, height * (i - left))
        stack.append(i)
    return best
```

## 13. Detailed dry run
Daily temperatures [73, 74, 75, 71, 69, 72, 76]:

| i | t | pops (answer = i − j) | stack after (temps) |
|---|---|---|---|
| 0 | 73 | – | [73] |
| 1 | 74 | 73 → 1 | [74] |
| 2 | 75 | 74 → 1 | [75] |
| 3 | 71 | – | [75, 71] |
| 4 | 69 | – | [75, 71, 69] |
| 5 | 72 | 69 → 1, 71 → 2 | [75, 72] |
| 6 | 76 | 72 → 1, 75 → 4 | [76] |

## 14. Edge cases
Equal values (strict vs non-strict comparison changes results), circular arrays (iterate 2n), leftover stack
elements (answer = default), need for a sentinel.

## 15. Common mistakes
- Storing values instead of indices when distances are needed.
- Wrong comparison direction.
- Double counting equal elements in contribution problems (use strict on one side, non-strict on the other).
- Forgetting to flush the stack at the end.

## 16. When NOT to use this approach
Queries over arbitrary ranges (segment tree), or when you need the max of a sliding window (monotonic deque).

## 17. Interview tips
Say what the stack represents: "indices whose next warmer day hasn't been found yet; temperatures are decreasing
because a warmer day would have resolved them." Then explain O(n) via push/pop counting.

## 18. Practice problems
STK-004, STK-005, STK-006, STK-007, STK-010, STK-013, STK-014, SRT-011, TWP-007.
