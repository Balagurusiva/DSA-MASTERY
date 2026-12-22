# Matrix Traversal

> Treat 2D grids with boundaries, direction vectors and index arithmetic; decompose transformations into simple steps.

## 1. What is this approach?
A toolkit for 2D arrays: boundary-based traversal (spiral), direction vectors for neighbours, in-place
transformations (transpose + reverse), index mapping (k ↔ (k // n, k % n)), and grids as implicit graphs.

## 2. Why was this approach developed?
Grid problems are error-prone because of indices. A small set of reusable techniques keeps code correct: shrinking
boundaries, direction arrays, and separating "decide" from "modify" passes.

## 3. What type of problems require it?
Spiral order, rotate image, set matrix zeroes, search a sorted matrix, game-of-life style simulations, and all
grid BFS/DFS (islands, flood fill).

## 4. How to identify it from problem statements?
The input is `list[list[...]]` and the task involves walking it in a specific order, transforming it in place,
or exploring neighbours.

## 5. What clues indicate this pattern?
"spiral", "rotate 90°", "in place", "neighbours (4 or 8 directions)", "rows and columns sorted".

## 6. Brute-force approach
Copy into a new matrix, or use a visited matrix for traversal order: correct but O(m·n) extra space.

## 7. Optimized approach
- **Boundaries**: top/bottom/left/right shrink after each side (spiral).
- **Composition**: rotate = transpose + reverse each row.
- **In-place markers**: reuse the first row/column (set zeroes) or a sentinel value.
- **Direction vectors**: `DIRS = [(1,0), (-1,0), (0,1), (0,-1)]`.

## 8. Alternative approaches
Layer-by-layer 4-way swaps for rotation; visited set instead of boundaries; flatten-and-index for sorted matrices.

## 9. Comparison of approaches

| Task | Simple | In-place / optimal |
|---|---|---|
| Rotate | new matrix O(n²) space | transpose + reverse, O(1) |
| Set zeroes | row/col sets O(m+n) | first row/col markers O(1) |
| Spiral | visited matrix O(mn) | boundaries O(1) |

## 10. Time complexity
O(m·n) — every cell visited a constant number of times.

## 11. Space complexity
O(1) extra for in-place techniques; O(m·n) for visited sets / BFS queues.

## 12. Python implementation
```python
DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))

def neighbours(r, c, m, n):
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < m and 0 <= nc < n:
            yield nr, nc

def rotate(matrix):                       # clockwise, in place
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()

grid = [[0] * n for _ in range(m)]        # NOT [[0] * n] * m  (aliasing bug!)
```

## 13. Detailed dry run
Rotate [[1,2],[3,4]]: transpose → [[1,3],[2,4]]; reverse rows → [[3,1],[4,2]]. ✔

## 14. Edge cases
1×1, single row/column, non-square matrices (spiral), empty matrix.

## 15. Common mistakes
- `[[0]*n]*m` creates m references to the SAME row.
- Mixing up (row, col) with (x, y).
- Spiral: forgetting to re-check `top <= bottom` before the left/up passes.
- Modifying cells during a scan that later decisions depend on.

## 16. When NOT to use this approach
When the grid is really a graph problem (connectivity, shortest path) — then think BFS/DFS/Union-Find first.

## 17. Interview tips
Define `m, n = len(grid), len(grid[0])` and a `DIRS` tuple immediately. Talk through boundary conditions out loud.

## 18. Practice problems
ARR-011, ARR-012, ARR-013, BSR-010, GRA-001, GRA-002, BKT-011.
