# Searching & Sorting Algorithms

> Linear/binary search and the six classic sorts — what each does, why, and when it matters.

## 1. What is this approach?
Searching finds an element; sorting arranges elements in order. Sorting is the most common *preprocessing* step in
algorithms because order unlocks binary search, two pointers, greedy and merging.

## 2. Why was this approach developed?
Unordered data forces O(n) searches. Once sorted, searches are O(log n) and many pairwise problems become linear
scans. Different sorts trade stability, memory and worst-case guarantees.

## 3. What type of problems require it?
Implementing sorts (interviews still ask merge/quick sort), counting inversions (merge sort), k-th element
(quickselect), and any problem preprocessed by sorting.

## 4. How to identify it from problem statements?
"Sort without built-ins", "k-th largest", "count inversions", "stable order", or when sorting would make the
problem trivial.

## 5. What clues indicate this pattern?
Ordering matters, duplicates need grouping, closest pairs, intervals, scheduling.

## 6. Brute-force approach
**Linear search** O(n). **Bubble sort**: repeatedly swap adjacent out-of-order pairs, O(n²).
**Selection sort**: repeatedly select the minimum of the unsorted part, O(n²), few swaps.
**Insertion sort**: insert each element into the sorted prefix, O(n²) worst but O(n) on nearly-sorted data.

## 7. Optimized approach
**Merge sort**: split in half, sort halves, merge — Θ(n log n), stable, O(n) extra space.
**Quick sort**: partition around a pivot, recurse — O(n log n) average, O(n²) worst (randomise the pivot), in place.
**Heap sort**: build a heap, extract max n times — O(n log n) worst, in place, not stable.
**Binary search**: O(log n) on sorted data.

## 8. Alternative approaches
Counting sort / bucket sort / radix sort: O(n + k) when keys are small integers — not comparison-based, so they
beat the Ω(n log n) lower bound.

## 9. Comparison of approaches

| Sort | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | no |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | no |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | no |
| Counting | O(n + k) | O(n + k) | O(n + k) | O(k) | yes |
| Python `sorted` (Timsort) | O(n) | O(n log n) | O(n log n) | O(n) | yes |

## 10. Time complexity
See table. Comparison sorting has a proven lower bound of Ω(n log n).

## 11. Space complexity
See table. Merge sort needs O(n) buffers; quicksort uses O(log n) stack on average.

## 12. Python implementation
```python
def insertion_sort(a):
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:            # <= keeps it stable
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

import random
def quick_sort(a, lo=0, hi=None):          # Lomuto partition, random pivot
    if hi is None:
        hi = len(a) - 1
    if lo >= hi:
        return
    p = random.randint(lo, hi)
    a[p], a[hi] = a[hi], a[p]
    pivot, store = a[hi], lo
    for i in range(lo, hi):
        if a[i] < pivot:
            a[i], a[store] = a[store], a[i]
            store += 1
    a[store], a[hi] = a[hi], a[store]
    quick_sort(a, lo, store - 1)
    quick_sort(a, store + 1, hi)
```

## 13. Detailed dry run
Merge sort [4, 2, 1, 3]: split → [4, 2] and [1, 3] → [2, 4] and [1, 3] → merge: compare 2/1 → 1; 2/3 → 2;
4/3 → 3; append 4 → [1, 2, 3, 4]. Three levels of work: log₂4 = 2 merge levels × O(n).

## 14. Edge cases
Empty array, all equal (quicksort degenerates without 3-way partition), already sorted (naive pivot → O(n²)),
negative numbers.

## 15. Common mistakes
- Using `<` instead of `<=` in merge (loses stability).
- Choosing the first element as pivot on sorted input.
- Forgetting the leftovers after the merge loop.

## 16. When NOT to use this approach
In real code and most interviews, call `sorted()` / `.sort()` (Timsort) unless asked to implement. Don't sort when
order must be preserved (subarray problems) or when O(n) hashing suffices.

## 17. Interview tips
Know merge sort and quicksort cold, plus the stability and worst-case trade-offs. Mention Timsort is O(n) on
nearly-sorted data.

## 18. Practice problems
SRT-001, SRT-002, SRT-005, SRT-008, TWP-008, LNK-011, BSR-001.
