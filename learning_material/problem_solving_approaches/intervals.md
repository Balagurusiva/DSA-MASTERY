# Intervals

> Sort intervals by start (or end) and sweep once: overlaps become adjacent, so merging, counting and scheduling are linear after sorting.

## 1. What is this approach?
An interval is [start, end]. Two intervals overlap when `a.start <= b.end and b.start <= a.end` (closed) — or with
strict inequality, depending on whether touching counts. After sorting by start, an interval can only overlap the
**last** merged one.

## 2. Why was this approach developed?
Comparing every pair is O(n²). Sorting imposes an order where overlap checks are local, giving O(n log n).

## 3. What type of problems require it?
Merge intervals, insert interval, meeting rooms (can attend? how many rooms?), non-overlapping intervals,
intersections of two lists, employee free time, calendar booking, minimum interval per query.

## 4. How to identify it from problem statements?
Pairs of start/end times, ranges, bookings, meetings, segments on a line.

## 5. What clues indicate this pattern?
"overlapping", "merge", "free time", "rooms needed", "conflict", "cover", "book".

## 6. Brute-force approach
Compare every pair (O(n²)), or mark every time unit on a timeline (O(range)).

## 7. Optimized approach
| Task | Technique |
|---|---|
| Merge overlapping | sort by start; extend last or append |
| Max non-overlapping / min removals | sort by **end**; greedy |
| Rooms needed (max concurrent) | sort starts & ends separately (sweep) or min-heap of end times |
| Intersections of two sorted lists | two pointers; advance the one that ends first |
| Insert into sorted list | three phases: before, overlapping, after |

## 8. Alternative approaches
Sweep line with +1/−1 events, difference arrays for bounded coordinates, heaps for active intervals, balanced BSTs
(sortedcontainers) for dynamic bookings.

## 9. Comparison of approaches

| Approach | Time | Space | Best for |
|---|---|---|---|
| Pairwise compare | O(n²) | O(1) | tiny inputs |
| Sort + sweep | O(n log n) | O(n) | merge, counting |
| Heap of end times | O(n log n) | O(n) | rooms, active sets |
| Difference array | O(n + range) | O(range) | small coordinates |

## 10. Time complexity
O(n log n) for sorting; the sweep is O(n).

## 11. Space complexity
O(n) for output (O(1) extra beyond sorting otherwise).

## 12. Python implementation
```python
import heapq

def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    out = []
    for s, e in intervals:
        if out and s <= out[-1][1]:            # overlaps the last merged
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out

def min_rooms(intervals):
    intervals.sort(key=lambda x: x[0])
    ends = []                                  # min-heap of end times of active meetings
    for s, e in intervals:
        if ends and ends[0] <= s:              # a room freed up
            heapq.heapreplace(ends, e)
        else:
            heapq.heappush(ends, e)
    return len(ends)
```

## 13. Detailed dry run
merge([[1,3],[2,6],[8,10],[15,18]]): [1,3] → out; [2,6] overlaps (2 ≤ 3) → [1,6]; [8,10] → new; [15,18] → new.
Result [[1,6],[8,10],[15,18]].

## 14. Edge cases
Touching intervals ([1,2],[2,3]: overlap or not? read the problem), nested intervals ([1,10],[2,3]), single interval,
empty list, unsorted input.

## 15. Common mistakes
- Forgetting `max` when extending (nested intervals shrink the end otherwise).
- Sorting by start when the greedy needs end (non-overlapping count).
- Mutating the input when the caller expects it unchanged.

## 16. When NOT to use this approach
When intervals are queried dynamically with insertions/deletions at scale (use a segment tree or sorted container).

## 17. Interview tips
Ask: "Do touching intervals overlap?" and "Is the input sorted?" Both change the code.

## 18. Practice problems
INT-001 to INT-011, GRD-005, GRD-006, ARR-009.
