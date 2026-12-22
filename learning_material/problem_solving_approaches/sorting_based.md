# Sorting-Based Approaches

> Sort first to create structure: neighbours become meaningful, duplicates group together, and greedy choices become safe.

## 1. What is this approach?
Spend O(n log n) to sort, then solve with a simple scan, two pointers, binary search or greedy. Includes custom
orderings via `key=` or `cmp_to_key`.

## 2. Why was this approach developed?
Many questions about pairs or groups are hard on unordered data but trivial on sorted data: the closest pair is
adjacent, duplicates are adjacent, overlapping intervals are adjacent.

## 3. What type of problems require it?
Closest pairs, merging intervals, meeting rooms, greedy assignment (cookies, boats), largest number, frequency
ordering, h-index, car fleets, k-Sum.

## 4. How to identify it from problem statements?
The answer does **not** depend on the original order (or you can carry indices along), and relationships between
*neighbouring values* matter.

## 5. What clues indicate this pattern?
"minimum difference", "closest", "overlapping", "schedule", "assign", "largest arrangement", "rank", "order by".

## 6. Brute-force approach
Compare all pairs: O(n²).

## 7. Optimized approach
Sort with the right key, then a linear pass. Choosing the key IS the insight:
- intervals by start (merge) or by end (max non-overlapping)
- tuple keys for multi-level order: `key=lambda x: (-freq[x], x)`
- `cmp_to_key` when order depends on pairs (largest number: a+b vs b+a)

## 8. Alternative approaches
Hashing (if only grouping is needed, O(n)), heaps (only top k needed), counting/bucket sort (bounded keys).

## 9. Comparison of approaches

| Need | Best tool | Time |
|---|---|---|
| Group equal items | hash map | O(n) |
| Full order | sort | O(n log n) |
| Top k only | heap | O(n log k) |
| Bounded integer keys | counting/bucket | O(n + k) |

## 10. Time complexity
O(n log n) for the sort + O(n) scan.

## 11. Space complexity
O(n) for `sorted()` (Timsort), O(1)-ish for `.sort()` in place (Timsort still may use O(n) buffer).

## 12. Python implementation
```python
from functools import cmp_to_key

pairs.sort(key=lambda p: (p[0], -p[1]))          # start asc, end desc
words.sort(key=lambda w: (-count[w], w))          # freq desc, then alphabetical

def largest_number(nums):
    s = list(map(str, nums))
    s.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))
    return '0' if s[0] == '0' else ''.join(s)

order = sorted(range(len(nums)), key=nums.__getitem__)   # sort indices, keep originals
```

## 13. Detailed dry run
Minimum absolute difference [4, 2, 1, 3] → sorted [1, 2, 3, 4]; adjacent differences 1, 1, 1 → pairs
[1,2], [2,3], [3,4]. Without sorting you'd compare 6 pairs; with n = 10⁵ that's 5·10⁹.

## 14. Edge cases
Stable ties, negative values in keys, sorting mutates the input (copy if needed), original indices lost.

## 15. Common mistakes
- Sorting when the problem is about contiguous subarrays (destroys structure).
- Wrong tie-breaking.
- Forgetting sort is O(n log n) when claiming O(n).

## 16. When NOT to use this approach
Order-dependent problems (subarrays, sequences), streaming data, or when O(n) hashing is enough.

## 17. Interview tips
Say why sorting is safe ("the answer doesn't depend on original order"). For greedy-after-sort, give the
exchange argument.

## 18. Practice problems
SRT-003, SRT-004, SRT-006, SRT-007, SRT-009, SRT-010, SRT-011, TWP-011, GRD-001, GRD-011, INT-001, INT-009.
