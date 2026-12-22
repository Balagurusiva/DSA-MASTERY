# Dynamic Programming: 2D, Strings & Intervals

> When the state needs two coordinates — a grid cell, positions in two strings, or a subarray [i..j] — fill a 2D table in dependency order.

## 1. What is this approach?
`dp[i][j]` stores the answer for a subproblem described by two indices:
- **Grid DP**: best/count of paths to cell (i, j).
- **Two-sequence DP**: answer for prefixes `a[:i]` and `b[:j]` (LCS, edit distance).
- **Interval DP**: answer for the subarray `[i..j]`, built from smaller intervals (burst balloons, palindromes).

## 2. Why was this approach developed?
Comparing two sequences or exploring grid paths by brute force is exponential; the number of distinct
(i, j) states is only O(n·m).

## 3. What type of problems require it?
Unique paths, minimum path sum, longest common subsequence, edit distance, longest palindromic subsequence,
distinct subsequences, burst balloons, matrix chain multiplication.

## 4. How to identify it from problem statements?
Two strings/arrays compared together; grid movement restricted to right/down; "subsequence" across two sequences;
"merge/burst/cut in some order" (interval DP).

## 5. What clues indicate this pattern?
"minimum operations to convert word1 to word2", "common subsequence", "paths from top-left to bottom-right",
"order of removal affects the score", n ≤ 500–1000 (O(n²)–O(n³) budget).

## 6. Brute-force approach
Recursively try all edits/alignments/paths: exponential.

## 7. Optimized approach
Decide what happens to the **last** characters / cell / element:
- **LCS**: if `a[i−1] == b[j−1]`: `dp[i][j] = dp[i−1][j−1] + 1`, else `max(dp[i−1][j], dp[i][j−1])`.
- **Edit distance**: equal → `dp[i−1][j−1]`; else `1 + min(insert dp[i][j−1], delete dp[i−1][j], replace dp[i−1][j−1])`.
- **Grid**: `dp[i][j] = grid[i][j] + min(dp[i−1][j], dp[i][j−1])`.
- **Interval DP**: choose the element k that is handled **last** inside (i, j):
  `dp[i][j] = max over k of dp[i][k] + dp[k][j] + cost(i, k, j)`; iterate by increasing interval length.

## 8. Alternative approaches
Memoized recursion on (i, j); rolling 1D arrays for grid and LCS (only the previous row is needed).

## 9. Comparison of approaches

| Approach | Time | Space |
|---|---|---|
| Brute force recursion | O(2^(n+m)) or O(3ⁿ) | O(n + m) |
| 2D tabulation | O(n·m) | O(n·m) |
| Rolling row | O(n·m) | O(min(n, m)) |
| Interval DP | O(n³) | O(n²) |

## 10. Time complexity
O(n·m) for grid/two-sequence DP; O(n³) for interval DP.

## 11. Space complexity
O(n·m), often reducible to one row.

## 12. Python implementation
```python
def lcs(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]   # row/col 0 = empty prefix
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[n][m]

def edit_distance(a, b):
    n, m = len(a), len(b)
    prev = list(range(m + 1))                   # a[:0] -> b[:j] needs j inserts
    for i in range(1, n + 1):
        cur = [i] + [0] * m
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(prev[j], cur[j - 1], prev[j - 1])
        prev = cur
    return prev[m]

def burst_balloons(nums):                       # interval DP
    vals = [1] + nums + [1]
    n = len(vals)
    dp = [[0] * n for _ in range(n)]            # dp[i][j]: best for open interval (i, j)
    for length in range(2, n):
        for i in range(n - length):
            j = i + length
            for k in range(i + 1, j):           # k is the LAST balloon burst in (i, j)
                dp[i][j] = max(dp[i][j], dp[i][k] + dp[k][j] + vals[i] * vals[k] * vals[j])
    return dp[0][n - 1]
```

## 13. Detailed dry run
edit_distance("horse", "ros"):

|   | "" | r | o | s |
|---|---|---|---|---|
| "" | 0 | 1 | 2 | 3 |
| h | 1 | 1 | 2 | 3 |
| o | 2 | 2 | 1 | 2 |
| r | 3 | 2 | 2 | 2 |
| s | 4 | 3 | 3 | 2 |
| e | 5 | 4 | 4 | 3 |

Answer 3 (replace h→r, delete r, delete e).

## 14. Edge cases
Empty strings (answer = other length), single row/column grids, obstacles at start/end, identical strings.

## 15. Common mistakes
- Forgetting the extra row/column for empty prefixes, causing index errors.
- Mixing up which neighbour means insert vs delete.
- Interval DP iterated by i, j instead of by **length** — smaller intervals aren't ready yet.
- In interval DP, choosing the first balloon to burst (its neighbours change) instead of the last.

## 16. When NOT to use this approach
If only one dimension matters (1D DP), or the grid allows moves in all directions with costs (use Dijkstra/BFS —
there's no topological order).

## 17. Interview tips
Draw the small table on the whiteboard and fill 2–3 cells by hand; it convinces the interviewer and catches
off-by-one errors. Mention the rolling-array optimisation.

## 18. Practice problems
DPR-009, DPR-010, DPR-011, DPR-012, DPR-019, STR-006, STR-011.
