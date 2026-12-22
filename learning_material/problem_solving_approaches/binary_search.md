# Binary Search

> Repeatedly halve a search space whose elements satisfy a monotonic condition. Think "find the first True", not "find the element".

## 1. What is this approach?
Binary search keeps an interval that must contain the answer and halves it each step by testing the middle. It
works on any **monotonic predicate**: a function that is False…False True…True over the search space.

## 2. Why was this approach developed?
A linear scan ignores structure. If one comparison tells you which half contains the answer, you need only
log₂(n) comparisons — 20 for a million elements.

## 3. What type of problems require it?
Search in sorted arrays, first/last occurrence, insert position, rotated arrays, peak finding, sorted matrices,
median of two sorted arrays — and every "binary search on answer" problem.

## 4. How to identify it from problem statements?
Sorted input, "O(log n)" requirement, or the ability to discard half of the candidates after one check.

## 5. What clues indicate this pattern?
"sorted", "rotated sorted", "find first/last position", "O(log n)", "peak", "insert position", huge n with a
cheap check.

## 6. Brute-force approach
Linear scan: O(n).

## 7. Optimized approach
Use ONE template — lower bound (first index where `pred` is True) on a half-open range:
```python
lo, hi = 0, n            # answer in [lo, hi]; hi = n means "none"
while lo < hi:
    mid = (lo + hi) // 2
    if pred(mid):
        hi = mid         # mid could be the answer
    else:
        lo = mid + 1     # mid is definitely not
return lo
```
Exact search, insert position, first/last occurrence and rotated-array minimum are all this template with a
different `pred`.

## 8. Alternative approaches
`bisect_left` / `bisect_right` (built-in lower/upper bound); closed-interval template `while lo <= hi` for exact
matches; exponential search for unbounded ranges.

## 9. Comparison of approaches

| Approach | Time | Notes |
|---|---|---|
| Linear scan | O(n) | no structure needed |
| Binary search | O(log n) | needs monotonic predicate |
| `bisect` module | O(log n) | fastest to write; know what it returns |

## 10. Time complexity
O(log n) iterations × cost of the predicate.

## 11. Space complexity
O(1) iterative; O(log n) recursive.

## 12. Python implementation
```python
from bisect import bisect_left, bisect_right

def first_last(nums, target):
    lo = bisect_left(nums, target)
    if lo == len(nums) or nums[lo] != target:
        return [-1, -1]
    return [lo, bisect_right(nums, target) - 1]

def find_min_rotated(nums):        # predicate: nums[i] <= nums[-1]
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]
```

## 13. Detailed dry run
Lower bound of 5 in [1, 3, 5, 5, 7] (pred: nums[i] ≥ 5):

| lo | hi | mid | nums[mid] | pred | action |
|---|---|---|---|---|---|
| 0 | 5 | 2 | 5 | True | hi = 2 |
| 0 | 2 | 1 | 3 | False | lo = 2 |
| 2 | 2 | – | – | – | return 2 |

## 14. Edge cases
Empty array, target smaller/larger than all, duplicates, two-element arrays, answer "doesn't exist" (lo == n).

## 15. Common mistakes
- Mixing templates (`lo <= hi` with `hi = mid`) → infinite loops.
- Searching for the LAST true with `mid = (lo + hi) // 2` and `lo = mid` → infinite loop; use `(lo + hi + 1) // 2`.
- Off-by-one in returned index.
- Applying it to non-monotonic data.

## 16. When NOT to use this approach
Unsorted data where sorting costs more than a linear scan for a single query, or predicates that aren't monotonic.

## 17. Interview tips
Name the predicate out loud: "I'm searching for the first index where nums[i] ≥ target." Then the template writes
itself. Test on a 1- and 2-element array before declaring done.

## 18. Practice problems
BSR-001, BSR-002, BSR-003, BSR-004, BSR-005, BSR-009, BSR-010, BSR-013, TRI-005, DPR-006.
