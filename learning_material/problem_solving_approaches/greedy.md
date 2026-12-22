# Greedy Algorithms

> Make the locally best choice at each step and never reconsider — correct ONLY when you can prove no better solution is lost.

## 1. What is this approach?
A greedy algorithm builds a solution step by step, always choosing what looks best right now (smallest, largest,
earliest-ending, furthest-reaching), without backtracking.

## 2. Why was this approach developed?
When a problem has the **greedy-choice property** (a locally optimal choice is part of some optimal solution) and
**optimal substructure**, greedy gives O(n) or O(n log n) solutions where DP or search would be slower.

## 3. What type of problems require it?
Interval scheduling (arrows, non-overlapping intervals), jump game, gas station, partition labels, assign cookies,
task scheduling, Huffman-style merging, candy (two passes), two-city scheduling.

## 4. How to identify it from problem statements?
Optimisation (min/max) where sorting by some key seems to settle the order of decisions, and small examples never
show a case where the "obvious" choice loses.

## 5. What clues indicate this pattern?
"minimum number of ... to cover", "maximum number of non-overlapping", "can you reach", "assign/match", intervals,
deadlines, "at each step choose".

## 6. Brute-force approach
Try all choice sequences (exponential) or DP over states.

## 7. Optimized approach
1. Guess the greedy rule (sort by end time, take the largest, reach furthest, ...).
2. **Try to break it** with small counter-examples.
3. **Prove** it with an exchange argument: take any optimal solution that differs from greedy at the first
   decision; swap in the greedy choice; show the solution is still valid and no worse.

## 8. Alternative approaches
DP (when greedy fails, e.g. coin change with arbitrary coins, 0/1 knapsack), heaps for "best available" greedy,
binary search on answer + greedy check.

## 9. Comparison of approaches

| Problem | Greedy works? | Why |
|---|---|---|
| Fractional knapsack | yes | take best ratio first |
| 0/1 knapsack | **no** | indivisible items → DP |
| Coin change (US coins) | yes | canonical system |
| Coin change ([1, 3, 4], 6) | **no** | greedy 4+1+1, optimal 3+3 |
| Interval scheduling | yes (earliest end) | exchange argument |

## 10. Time complexity
Usually O(n log n) for sorting + O(n) scan.

## 11. Space complexity
O(1) to O(n).

## 12. Python implementation
```python
def max_non_overlapping(intervals):          # earliest end first
    intervals.sort(key=lambda x: x[1])
    count, end = 0, float('-inf')
    for s, e in intervals:
        if s >= end:
            count += 1
            end = e
    return count

def can_jump(nums):                          # furthest reach
    reach = 0
    for i, x in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + x)
    return True
```

## 13. Detailed dry run
Arrows for balloons [[10,16], [2,8], [1,6], [7,12]] sorted by end → [1,6], [2,8], [7,12], [10,16]. Shoot at 6
(bursts [1,6], [2,8]); [7,12] starts after 6 → shoot at 12 (bursts [7,12], [10,16]). 2 arrows.

## 14. Edge cases
Ties in the sort key, empty input, touching intervals (does start == end overlap?), already-optimal inputs.

## 15. Common mistakes
- Trusting greedy without trying counter-examples.
- Sorting by the wrong key (start vs end).
- Using greedy for 0/1 choices with unequal weights.

## 16. When NOT to use this approach
When a counter-example exists, when choices affect future options in complex ways (use DP), or when you can't
articulate a proof.

## 17. Interview tips
Always say: "Greedy works here because ..." with an exchange argument. If you can't, mention DP as the safe
alternative. Interviewers often ask "why is greedy correct?"

## 18. Practice problems
GRD-001 to GRD-012, HEP-005, HEP-008, HEP-009, HEP-011, TWP-011, INT-003.
