# Disjoint Set Union (Union-Find)

> Maintain groups that only ever merge: `find` returns a group's representative, `union` merges two groups — both nearly O(1).

## 1. What is this approach?
Each element points to a parent; the root is the group's representative. `find(x)` follows parents to the root.
`union(a, b)` links one root under the other. **Path compression** and **union by size/rank** keep trees flat.

## 2. Why was this approach developed?
Re-running BFS/DFS after every new edge to answer "are these connected?" is expensive. DSU answers connectivity
incrementally in amortized near-constant time.

## 3. What type of problems require it?
Number of provinces/components, redundant connection (cycle detection in undirected graphs), Kruskal's MST,
accounts merge, number of islands II (dynamic), equations possible, grouping equivalent items.

## 4. How to identify it from problem statements?
Edges/merges arrive over time and you ask about connectivity or group counts; or you need to detect when an edge
creates a cycle.

## 5. What clues indicate this pattern?
"connected components", "merge groups", "are x and y in the same group", "redundant edge", "minimum cost to connect
all" (Kruskal).

## 6. Brute-force approach
BFS/DFS from scratch for every query: O(V + E) per query.

## 7. Optimized approach
```
find(x): while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
union(a, b): ra, rb = find(a), find(b); if ra == rb → already connected (cycle!)
             else attach smaller tree under larger
```

## 8. Alternative approaches
BFS/DFS (static graphs, simpler), adjacency + component labels.

## 9. Comparison of approaches

| Approach | Static components | Dynamic unions | Cycle detection (undirected) |
|---|---|---|---|
| DFS/BFS | O(V + E) | rerun each time | yes |
| Union-Find | O(E α(V)) | O(α(V)) each | yes, incremental |

## 10. Time complexity
O(α(n)) amortized per operation (α ≤ 4 in practice).

## 11. Space complexity
O(n).

## 12. Python implementation
```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                 # already connected → this edge closes a cycle
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True
```

## 13. Detailed dry run
Edges [1,2], [1,3], [2,3]: union(1,2) ✓, union(1,3) ✓ (3 joins the group of 1), union(2,3): find(2) = find(3) = 1
→ returns False → [2,3] is redundant.

## 14. Edge cases
1-indexed nodes (allocate n + 1), self-loops, repeated edges, unions with themselves.

## 15. Common mistakes
- Linking `parent[a] = b` instead of linking roots.
- Forgetting path compression (degrades to O(n)).
- Using DSU for directed graphs (it ignores direction).

## 16. When NOT to use this approach
Need actual paths or distances (BFS), directed connectivity, or edges are deleted (DSU doesn't support splits).

## 17. Interview tips
Write the 15-line class from memory. Mention α(n) and that `union` returning False detects cycles.

## 18. Practice problems
GRA-007, GRA-010, GRA-011, GRA-001.
