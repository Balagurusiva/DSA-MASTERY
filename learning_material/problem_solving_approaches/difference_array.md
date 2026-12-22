# Difference Array

> Apply many "add v to every element in [l, r]" updates in O(1) each by marking only the boundaries, then rebuild with one prefix sum.

## 1. What is this approach?
A difference array `diff` stores changes between consecutive elements. To add v to the range [l, r]:
`diff[l] += v; diff[r + 1] −= v`. A final prefix sum over `diff` reconstructs the actual values.

## 2. Why was this approach developed?
Applying each range update directly costs O(range length) — up to O(n·q) total. Difference arrays are the inverse
of prefix sums: they make *updates* O(1) instead of queries.

## 3. What type of problems require it?
Flight bookings, car pooling, counting overlapping intervals at each point, "range increment then report",
sweep-line occupancy.

## 4. How to identify it from problem statements?
Many range-add operations followed by a single read (or a max/feasibility check) of the final array.

## 5. What clues indicate this pattern?
- "for each booking/trip/operation add x to positions l..r"
- "maximum number of overlapping ...", "is capacity ever exceeded"
- Coordinates bounded (≤ 10⁶) so an array over positions is affordable.

## 6. Brute-force approach
Loop over every position in every range: O(n·q).

## 7. Optimized approach
Mark +v at the start and −v just after the end. The running sum "turns on" v at l and "turns it off" after r.

## 8. Alternative approaches
- Sweep line with sorted events (+v at start, −v at end) — when coordinates are huge/sparse.
- Fenwick tree with range updates — when queries are interleaved with updates.

## 9. Comparison of approaches

| Approach | Update | Final read | Best when |
|---|---|---|---|
| Direct | O(len) | O(1) | few, short ranges |
| Difference array | O(1) | O(n) once | dense coordinates, read once |
| Sorted events | O(1) + sort | O(q log q) | sparse/huge coordinates |
| Fenwick | O(log n) | O(log n) | interleaved updates/queries |

## 10. Time complexity
O(n + q).

## 11. Space complexity
O(n) for the diff array (size n + 1).

## 12. Python implementation
```python
def apply_range_adds(n, updates):          # updates: (l, r, v), inclusive
    diff = [0] * (n + 1)
    for l, r, v in updates:
        diff[l] += v
        diff[r + 1] -= v
    out, running = [], 0
    for i in range(n):
        running += diff[i]
        out.append(running)
    return out
```

## 13. Detailed dry run
n = 5, updates (0,1,10), (1,2,20), (1,4,25):
diff after updates = [10, 45, −10, −20, 0, −25]
running sums → [10, 55, 45, 25, 25].

## 14. Edge cases
Range ending at the last index (diff needs n + 1 slots), 1-indexed input, half-open vs closed intervals.

## 15. Common mistakes
- diff array of size n (index r + 1 overflows).
- Mixing up inclusive/exclusive end (car pooling drops passengers AT `to`, so subtract at `to`, not `to + 1`).

## 16. When NOT to use this approach
Queries are interleaved with updates, or coordinates are up to 10⁹ (use event sorting / coordinate compression).

## 17. Interview tips
Describe it as "prefix sums in reverse". Mention the event-sorting alternative for large coordinates.

## 18. Practice problems
ARR-009, INT-010, INT-005 (sweep-line variant).
