# Two Pointers

> Move two indices through the data so each step provably eliminates candidates — turning O(n²) pair searches into O(n).

## 1. What is this approach?
Two indices traverse a sequence. Three main forms:
1. **Converging** (left/right from both ends) — sorted pair problems, palindromes, container.
2. **Read/write** (slow/fast in the same direction) — in-place compaction, dedupe, partition.
3. **Two sequences** (one pointer each) — merging, subsequence checks, intersections.

## 2. Why was this approach developed?
Brute-force pair search checks all O(n²) pairs. With structure (sortedness or a fixed scanning order), each pointer
move can rule out a whole row of pairs at once, so only O(n) moves are needed.

## 3. What type of problems require it?
Pair/triplet sums on sorted arrays, palindromes, reversing, merging sorted arrays, removing elements in place,
partitioning (Dutch flag), container with most water, trapping rain water.

## 4. How to identify it from problem statements?
The input is sorted (or can be sorted without losing what you need), you look for pairs/triplets, or you must
modify an array in place with O(1) extra space.

## 5. What clues indicate this pattern?
- "sorted array", "pair", "triplet", "closest sum"
- "in place", "O(1) extra space", "remove duplicates", "move zeroes"
- "palindrome", "reverse"
- two sorted inputs to combine

## 6. Brute-force approach
Nested loops over all pairs (i, j): O(n²); triplets O(n³).

## 7. Optimized approach
Converging pointers on sorted data: if `a[l] + a[r] < target`, then a[l] is too small even with the largest
partner, so **discard a[l]** (l += 1). Symmetric for too large. Every step discards one element → O(n).

## 8. Alternative approaches
- Hash map (unsorted input, keeps indices, O(n) space).
- Binary search for the partner (O(n log n)).

## 9. Comparison of approaches

| Approach | Time | Space | Needs sorted? |
|---|---|---|---|
| All pairs | O(n²) | O(1) | no |
| Binary search partner | O(n log n) | O(1) | yes |
| Hash map | O(n) | O(n) | no |
| Two pointers | O(n) (+ sort) | O(1) | yes |

## 10. Time complexity
O(n) per pass; O(n log n) if you sort first; k-Sum is O(n^(k−1)).

## 11. Space complexity
O(1) extra (sorting in place).

## 12. Python implementation
```python
def pair_sum_sorted(a, target):              # converging
    l, r = 0, len(a) - 1
    while l < r:
        s = a[l] + a[r]
        if s == target:
            return l, r
        if s < target:
            l += 1
        else:
            r -= 1
    return None

def remove_duplicates_sorted(a):             # read/write
    write = 1
    for read in range(1, len(a)):
        if a[read] != a[write - 1]:
            a[write] = a[read]
            write += 1
    return write
```

## 13. Detailed dry run
a = [1, 2, 4, 7, 11, 15], target = 15:

| l | r | a[l] + a[r] | move |
|---|---|---|---|
| 0 | 5 | 1 + 15 = 16 | too big → r−− |
| 0 | 4 | 1 + 11 = 12 | too small → l++ |
| 1 | 4 | 2 + 11 = 13 | too small → l++ |
| 2 | 4 | 4 + 11 = 15 | found (2, 4) |

## 14. Edge cases
Empty / single element, all duplicates, negative numbers, l == r (same element twice).

## 15. Common mistakes
- Using converging pointers on unsorted data.
- `while l <= r` when the same element can't be used twice.
- 3Sum duplicates: skipping only for i, not for l after a match.
- Infinite loops when neither pointer moves in some branch.

## 16. When NOT to use this approach
Unsorted input where you must return original indices (hash map), or when sorting destroys needed information
(subarray problems — order matters).

## 17. Interview tips
Always justify the pointer move: "a[l] can't pair with anything, because even the largest value is too small."
That proof is what interviewers look for.

## 18. Practice problems
TWP-001 to TWP-012, ARR-006, ARR-007, STR-002, STR-004, STR-005, STR-006, STR-007, INT-006, GRD-001.
