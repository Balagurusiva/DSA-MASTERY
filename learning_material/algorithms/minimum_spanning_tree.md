# Minimum Spanning Tree (Kruskal & Prim)

> Connect all nodes with minimum total edge weight: Kruskal adds cheapest safe edges (with union-find); Prim grows one tree from a start node.

## 1. What is this approach?
A spanning tree connects all V nodes with V − 1 edges and no cycles. The MST minimises the total weight.

## 2. Why was this approach developed?
Network design (cables, roads, pipelines) needs everything connected as cheaply as possible. Both algorithms rely
on the **cut property**: for any split of nodes into two groups, the cheapest edge crossing the split is in some MST.

## 3. What type of problems require it?
Min cost to connect all points, connecting cities, optimise water distribution, clustering.

## 4. How to identify it from problem statements?
"connect all", "minimum total cost", "every node reachable from every other", undirected weighted edges.

## 5. What clues indicate this pattern?
"minimum cost to connect", "network of all cities", complete graphs defined by coordinates.

## 6. Brute-force approach
Enumerate all spanning trees (exponential).

## 7. Optimized approach
**Kruskal:** sort edges by weight; add an edge if it joins two different components (DSU). Stop at V − 1 edges.
**Prim:** start from any node; repeatedly add the cheapest edge leaving the current tree (heap or O(V²) array scan
for dense graphs).

## 8. Alternative approaches
Borůvka's algorithm; Prim with a heap for sparse graphs.

## 9. Comparison of approaches

| Algorithm | Time | Best for |
|---|---|---|
| Kruskal | O(E log E) | sparse graphs, edge lists |
| Prim (heap) | O(E log V) | adjacency lists |
| Prim (array) | O(V²) | dense/complete graphs |

## 10. Time complexity
See table.

## 11. Space complexity
O(V + E) (Kruskal stores the edge list; Prim array version O(V)).

## 12. Python implementation
```python
def kruskal(n, edges):                 # edges: (w, u, v)
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total = used = 0
    for w, u, v in sorted(edges):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
            used += 1
            if used == n - 1:
                break
    return total

def prim_dense(n, weight):             # weight(i, j) -> cost
    in_tree, dist, total = [False] * n, [float('inf')] * n, 0
    dist[0] = 0
    for _ in range(n):
        u = min((i for i in range(n) if not in_tree[i]), key=dist.__getitem__)
        in_tree[u] = True
        total += dist[u]
        for v in range(n):
            if not in_tree[v]:
                dist[v] = min(dist[v], weight(u, v))
    return total
```

## 13. Detailed dry run
Points (0,0), (2,2), (3,10), (5,2), (7,0) with Manhattan weights: Prim adds (0,0) → (2,2) cost 4 → (5,2) cost 3 →
(7,0) cost 4 → (3,10) cost 9 (from (2,2)). Total 20.

## 14. Edge cases
Single node (cost 0), disconnected graph (no spanning tree), equal weights (multiple MSTs, same total).

## 15. Common mistakes
- Confusing MST with shortest paths (MST minimises the total, not source-to-target distance).
- Using Kruskal on a complete graph with 10⁶ edges when O(V²) Prim is simpler.

## 16. When NOT to use this approach
Directed graphs (needs arborescence algorithms), shortest path questions.

## 17. Interview tips
State the cut property in one sentence; choose Prim-array for complete graphs and say why.

## 18. Practice problems
GRA-011, GRA-007, GRA-010.
