# Backtracking (Subsets, Permutations, Combinations)

> Build candidates one choice at a time: choose → explore → un-choose. Prune any partial candidate that can't lead to a valid answer.

## 1. What is this approach?
A DFS over a tree of decisions. Each level makes one choice; the path from the root is the partial solution. When a
path completes, record it; when it becomes invalid, abandon it (prune) and undo the last choice.

## 2. Why was this approach developed?
Generating all candidates and filtering wastes time on hopeless candidates. Backtracking checks constraints on
*partial* candidates, cutting entire subtrees early.

## 3. What type of problems require it?
Subsets, permutations, combinations (with/without duplicates, with/without reuse), combination sum, letter
combinations, generate parentheses, palindrome partitioning, word search, N-Queens, Sudoku, IP addresses.

## 4. How to identify it from problem statements?
"Return ALL ...", "generate every ...", "find any arrangement satisfying constraints", small n (≤ 10–20).

## 5. What clues indicate this pattern?
"all subsets/permutations/combinations", "all valid ...", "place N items so that no two ...", n ≤ 15.

## 6. Brute-force approach
Generate every possible candidate (e.g. all 2^(2n) bracket strings) and filter the valid ones.

## 7. Optimized approach
The universal template:
```python
def backtrack(state):
    if is_complete(state):
        record(copy of state); return
    for choice in choices(state):
        if not valid(state, choice): continue      # prune
        make(choice)
        backtrack(state)
        undo(choice)                              # restore
```
Two knobs control most variants:

| Variant | Loop start | Duplicates |
|---|---|---|
| Subsets / combinations | `i` from `start` | – |
| Reuse allowed | recurse with `i` | – |
| Each element once | recurse with `i + 1` | – |
| Input has duplicates | sort first | skip `i > start and a[i] == a[i−1]` |
| Permutations | from 0 with `used[]` | skip dup if previous equal unused |

## 8. Alternative approaches
Iterative generation (subsets by doubling), bitmasks (subsets of n ≤ 20), `itertools` (combinations, permutations,
product), DP when only the count/optimum is needed.

## 9. Comparison of approaches

| Approach | When best |
|---|---|
| Backtracking | constraints prune strongly; need all solutions |
| Bitmask enumeration | subsets with n ≤ 20, simple checks |
| itertools | quick prototypes, no pruning |
| DP | only count/optimum needed, states repeat |

## 10. Time complexity
Subsets O(n·2ⁿ), permutations O(n·n!), combinations O(k·C(n,k)). Pruning helps in practice.

## 11. Space complexity
O(depth) for the path + recursion, plus the output.

## 12. Python implementation
```python
def subsets(nums):
    out, path = [], []
    def bt(start):
        out.append(path[:])                 # copy!
        for i in range(start, len(nums)):
            path.append(nums[i])
            bt(i + 1)
            path.pop()
    bt(0)
    return out

def permutations(nums):
    out, path, used = [], [], [False] * len(nums)
    def bt():
        if len(path) == len(nums):
            out.append(path[:]); return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True; path.append(x)
                bt()
                path.pop(); used[i] = False
    bt()
    return out
```

## 13. Detailed dry run
subsets([1, 2]):
```
bt(0) path=[]      record []
 ├ add 1 → bt(1) path=[1]   record [1]
 │   └ add 2 → bt(2) path=[1,2] record [1,2]; pop 2
 │ pop 1
 └ add 2 → bt(2) path=[2]   record [2]; pop 2
Result: [[], [1], [1, 2], [2]]
```

## 14. Edge cases
Empty input (one empty subset), duplicates, target unreachable, n = 1.

## 15. Common mistakes
- Appending `path` instead of `path[:]` (all results end up identical/empty).
- Forgetting to undo state (marks on a grid, used flags).
- Skipping duplicates globally instead of per level.
- Not sorting before duplicate skipping.

## 16. When NOT to use this approach
Large n (> 25) or when only a count/optimum is needed — look for DP or greedy.

## 17. Interview tips
Draw the decision tree for a tiny input first. State the branching factor and depth to give complexity. Mention
pruning conditions explicitly.

## 18. Practice problems
BKT-001 to BKT-014, REC-009, TRE-011, TRI-003.
