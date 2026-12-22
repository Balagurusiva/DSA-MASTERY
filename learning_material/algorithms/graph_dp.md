# Graph DP / Memoized DFS

> On a directed acyclic structure, the answer for a node depends on its successors: DFS with a cache computes each node once.

## 1. What is this approach?
If moving between states never cycles (strictly increasing values, moving right/down, a DAG of dependencies),
then `best(node) = combine(best(next) for next in successors)` is a valid recurrence. Memoized DFS evaluates it
in O(V + E) without explicitly topologically sorting.

## 2. Why was this approach developed?
Longest paths are NP-hard in general graphs, but in a DAG they're easy because there's a valid evaluation order.
Memoization discovers that order automatically.

## 3. What type of problems require it?
Longest increasing path in a matrix, longest path in a DAG, number of paths in a DAG, jump games with arbitrary
jumps, word chains, counting ways through dependency graphs.

## 4. How to identify it from problem statements?
Moves are allowed only to "bigger"/"later" states, so you can't return to a state; the question asks for the
longest/count/best over all paths.

## 5. What clues indicate this pattern?
"strictly increasing path", "from any cell", "longest chain", "number of paths from source to target" in a DAG.

## 6. Brute-force approach
DFS every path from every start without caching: exponential.

## 7. Optimized approach
1. Prove there are no cycles (e.g., values strictly increase along edges).
2. `dfs(u)` returns the best answer starting at u.
3. Cache results in an array/dict or with `@lru_cache`.
4. Answer = max/sum of `dfs(u)` over valid starts.

## 8. Alternative approaches
Explicit topological sort (Kahn) and DP in that order — avoids deep recursion; for grids, sort cells by value and
process in increasing order.

## 9. Comparison of approaches

| Approach | Time | Space | Recursion |
|---|---|---|---|
| Plain DFS from every cell | exponential | O(V) | yes |
| Memoized DFS | O(V + E) | O(V) | yes (depth up to V) |
| Topological order DP | O(V + E) | O(V) | no |

## 10. Time complexity
O(V + E); for an m × n grid O(m·n).

## 11. Space complexity
O(V) for the cache plus recursion depth.

## 12. Python implementation
```python
from functools import lru_cache

def longest_increasing_path(matrix):
    if not matrix:
        return 0
    m, n = len(matrix), len(matrix[0])

    @lru_cache(maxsize=None)
    def dfs(r, c):
        best = 1
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + dfs(nr, nc))
        return best

    return max(dfs(r, c) for r in range(m) for c in range(n))
```

## 13. Detailed dry run
[[9, 9, 4], [6, 6, 8], [2, 1, 1]]: dfs at the 1 (2, 1) → 2 (2, 0) → 6 (1, 0) → 9 (0, 0) gives 4. Each cell's value is
cached, so later starts reuse it. Answer 4.

## 14. Edge cases
Single cell, all equal values (answer 1 — no strictly increasing move), large grids (recursion depth: raise the
limit or use topological order).

## 15. Common mistakes
- Using a visited set as in BFS — unnecessary and wrong here; the strict ordering already prevents cycles, and
  visited sets block reuse.
- Applying memoized DFS to graphs **with** cycles (results become incorrect).

## 16. When NOT to use this approach
Graphs with cycles (use shortest-path algorithms or SCC condensation), or when a shortest path rather than longest
is asked in an unweighted graph (BFS).

## 17. Interview tips
State why the graph is acyclic before memoizing — that's the correctness argument.

## 18. Practice problems
DPR-017, DPR-007, GRA-005.
