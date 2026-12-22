# Heaps & Priority Queues

> A heap gives the smallest (or largest) element in O(1) and insert/remove in O(log n) — the tool for "top k", "next best", merging sorted streams and running medians.

## 1. What is this approach?
A binary heap is a complete binary tree stored in an array where each parent ≤ its children (min-heap). Python's
`heapq` implements a min-heap on a list. For a max-heap, push negated values.

## 2. Why was this approach developed?
Sorting gives full order (O(n log n)) when often you only need the current minimum repeatedly while elements keep
arriving or changing. A heap maintains just enough order for that.

## 3. What type of problems require it?
Top k / k-th largest, k closest points, merge k sorted lists, median of a stream (two heaps), task scheduling,
Dijkstra, greedy with "pick the best available" (IPO, furthest building), Huffman-style merging.

## 4. How to identify it from problem statements?
"k largest/smallest/most frequent", "repeatedly take the max/min", "stream", "merge k sorted", "median as numbers
arrive", "schedule by priority".

## 5. What clues indicate this pattern?
You repeatedly need an extreme element of a set that changes over time.

## 6. Brute-force approach
Sort after every change (O(n log n) each) or scan for the min each time (O(n)).

## 7. Optimized approach
| Need | Heap pattern |
|---|---|
| k largest | **min-heap of size k** (root = k-th largest) |
| k smallest | max-heap of size k |
| merge k sorted | heap of each list's current front |
| median | max-heap (lower half) + min-heap (upper half), balanced |
| best available under a threshold | sort by threshold + heap of unlocked items |

## 8. Alternative approaches
Sorting (static data), quickselect (one-off k-th element, O(n) average), bucket sort (bounded keys), sorted
containers / BSTs (need deletion by value).

## 9. Comparison of approaches

| Approach | k largest | Streaming? |
|---|---|---|
| Sort | O(n log n) | no |
| Heap of size k | O(n log k) | yes |
| Quickselect | O(n) avg | no |
| Bucket sort | O(n) | no (bounded keys only) |

## 10. Time complexity
push/pop O(log n), peek O(1), heapify O(n).

## 11. Space complexity
O(n) or O(k) for bounded heaps.

## 12. Python implementation
```python
import heapq

heap = []
heapq.heappush(heap, 5)
smallest = heap[0]                      # peek
heapq.heappop(heap)
heapq.heapify(nums)                     # O(n) in place
heapq.nlargest(3, nums); heapq.nsmallest(3, nums, key=abs)

heapq.heappush(heap, -x)                # max-heap via negation
heapq.heappush(heap, (priority, i, item))   # tie-breaker i avoids comparing items

def kth_largest(nums, k):
    h = []
    for x in nums:
        heapq.heappush(h, x)
        if len(h) > k:
            heapq.heappop(h)
    return h[0]
```

## 13. Detailed dry run
k-th largest (k = 2) of [3, 2, 1, 5, 6, 4]: heap evolves [3] → [2, 3] → [1, 2, 3] → pop → [2, 3] → [2, 3, 5] → pop
→ [3, 5] → [3, 5, 6] → pop → [5, 6] → [4, 5, 6] → pop → [5, 6]. Root 5 is the 2nd largest.

## 14. Edge cases
Ties (add a tie-breaker to tuples), comparing incomparable objects, negation with zero, empty heap pops.

## 15. Common mistakes
- Using a max-heap of size n for "k largest" (O(n log n), loses the point).
- Pushing objects without a tie-breaker → TypeError when priorities tie.
- Forgetting heapq is a MIN-heap.
- Expecting the heap list to be sorted (only heap[0] is guaranteed).

## 16. When NOT to use this approach
Need arbitrary deletions/lookups by value (use sorted containers or lazy deletion), or only one extreme once (a
single scan is O(n)).

## 17. Interview tips
Explain why a min-heap of size k gives the k largest: "anything smaller than the root can't be in the top k".
Mention `heapq.heapreplace` / `heappushpop` for efficiency.

## 18. Practice problems
HEP-001 to HEP-013, LNK-012, HSH-004, INT-005, GRA-009.
