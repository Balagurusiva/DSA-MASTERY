# Brute Force & Simulation

> Enumerate every candidate (or simulate the rules literally). Always your first correct solution — and the map to the optimized one.

## 1. What is this approach?
Brute force tries every possible candidate answer and checks each one. Simulation follows the problem's rules step by
step exactly as described. Both prioritise correctness over speed.

## 2. Why was this approach developed?
Every optimized algorithm is a brute force with the waste removed. You can't remove waste you haven't identified,
so writing the brute force first gives you (a) a correct baseline, (b) a test oracle, and (c) a clear view of
what is repeated.

## 3. What type of problems require it?
- Tiny inputs (n ≤ 10–20) where exponential search is acceptable.
- Simulation problems where the rules ARE the algorithm (parsing, games, string formatting).
- As step 1 of every other problem.

## 4. How to identify it from problem statements?
Small constraints, "simulate", "process the following operations", detailed step-by-step rules, or when no
structure (sorting, monotonicity, overlapping subproblems) is apparent.

## 5. What clues indicate this pattern?
- n ≤ 20 or explicitly tiny inputs.
- "Return the state after performing these steps".
- Parsing / formatting tasks (Roman numerals, atoi, path simplification).

## 6. Brute-force approach
Enumerate: all pairs (O(n²)), all subarrays (O(n²) or O(n³)), all subsets (O(2ⁿ)), all permutations (O(n!)).
Check each against the condition.

## 7. Optimized approach
Brute force is not optimized by definition — its value is in exposing the bottleneck. Ask: *which loop is
repeating work?* Then apply hashing, prefix sums, pointers, binary search or DP.

## 8. Alternative approaches
Pruned brute force (backtracking), meet-in-the-middle (split search in halves), early termination.

## 9. Comparison of approaches

| Approach | When it's fine | When it fails |
|---|---|---|
| Full enumeration | n tiny | n ≥ 10⁴ for O(n²) |
| Simulation | rules are cheap per step | steps are huge (simulate 10⁹ steps) |
| Pruned search | strong constraints prune early | adversarial inputs |

## 10. Time complexity
Number of candidates × cost to check each candidate.

## 11. Space complexity
Usually O(1)–O(n) beyond the input.

## 12. Python implementation
```python
def has_pair_with_sum(nums, target):
    # brute force: every pair i < j
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return True
    return False
```

## 13. Detailed dry run
nums = [3, 8, 1], target = 9: (3,8)=11 ✗, (3,1)=4 ✗, (8,1)=9 ✓ → True. Notice: for each i we *search* for
`target - nums[i]` — that repeated search is the waste a hash set removes.

## 14. Edge cases
Empty input, single element, duplicates, i == j (using the same element twice).

## 15. Common mistakes
- Skipping brute force entirely and getting lost in an optimization.
- Off-by-one in pair loops (j should start at i + 1).
- Simulation without carefully re-reading the rules.

## 16. When NOT to use this approach
As a final answer when constraints are large (n ≥ 10⁴ for quadratic). Don't submit it — use it to think.

## 17. Interview tips
Say the brute force and its complexity in 30 seconds, then: "the bottleneck is ___, so I can optimize with ___."
Interviewers want to see this transition.

## 18. Practice problems
STR-003, STR-008, STR-009, STR-010, QUE-011 — and the brute-force step of every problem in the bank.
