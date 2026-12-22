# Divide and Conquer

> Split the problem into independent parts, solve each recursively, and combine — often turning O(n²) into O(n log n).

## 1. What is this approach?
Three steps: **divide** the input (usually in halves), **conquer** each part recursively, **combine** the partial
answers. Unlike DP, the subproblems don't overlap.

## 2. Why was this approach developed?
If combining two solved halves is cheap (O(n)), the total cost is O(n log n) — far better than comparing all pairs.
Sorted halves in particular let you count/merge cross pairs in linear time.

## 3. What type of problems require it?
Merge sort, quicksort/quickselect, counting inversions, fast exponentiation, building trees from traversals,
maximum subarray (D&C version), different ways to add parentheses, merge k lists pairwise, closest pair of points.

## 4. How to identify it from problem statements?
The answer for the whole can be built from answers for halves plus some "cross" information; or a structure
(tree, expression) naturally splits at a root/operator.

## 5. What clues indicate this pattern?
"count pairs i < j with property" (inversions), "sort without built-ins", "k-th element", expressions with
operators, preorder/inorder reconstruction.

## 6. Brute-force approach
Check all pairs or all orderings: O(n²) or worse.

## 7. Optimized approach
Design the **combine** step: what must you know about the left and right halves to compute cross-boundary
answers? For inversions: if both halves are sorted, every time you take from the right half during the merge, it
forms inversions with all remaining left elements.

## 8. Alternative approaches
Iterative bottom-up merging; Fenwick tree for inversions; DP if subproblems overlap (then memoize).

## 9. Comparison of approaches

| Problem | Brute force | D&C |
|---|---|---|
| Sorting | O(n²) | O(n log n) merge sort |
| Inversions | O(n²) | O(n log n) |
| Power x^n | O(n) | O(log n) |
| k-th largest | O(n log n) sort | O(n) avg quickselect |

## 10. Time complexity
Master Theorem: T(n) = aT(n/b) + f(n). Two halves + linear combine → O(n log n).

## 11. Space complexity
Recursion depth O(log n) for balanced splits + merge buffers O(n).

## 12. Python implementation
```python
def count_inversions(a):
    def solve(arr):
        if len(arr) <= 1:
            return arr, 0
        mid = len(arr) // 2
        left, x = solve(arr[:mid])
        right, y = solve(arr[mid:])
        merged, i, j, cross = [], 0, 0, 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
                cross += len(left) - i          # right[j] < all remaining left
        merged += left[i:] + right[j:]
        return merged, x + y + cross
    return solve(a)[1]
```

## 13. Detailed dry run
[2, 4, 1, 3, 5]: left [2, 4] (0 inv), right [1, 3, 5] (0 inv). Merge: 1 < 2 → +2 (pairs (2,1), (4,1)); 2; 3 < 4 →
+1 ((4,3)); 4; 5. Total 3.

## 14. Edge cases
Odd lengths, duplicates (use `<=` to avoid counting equal pairs), empty input.

## 15. Common mistakes
- Combine step that is O(n²), which destroys the benefit.
- Unbalanced splits (quicksort with bad pivots).
- Overlapping subproblems without memoization (that's DP).

## 16. When NOT to use this approach
When subproblems overlap heavily (use DP) or a linear scan exists (Kadane beats D&C max subarray).

## 17. Interview tips
Write the recurrence and solve it out loud: "T(n) = 2T(n/2) + O(n), so O(n log n)."

## 18. Practice problems
SRT-001, SRT-002, SRT-005, REC-002, REC-006, TRE-012, LNK-011, LNK-012.
