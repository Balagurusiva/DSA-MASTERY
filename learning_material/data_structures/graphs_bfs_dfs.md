# Graphs: Representation, BFS & DFS

> Model entities as nodes and relationships as edges; then BFS finds shortest unweighted paths and DFS explores connectivity.

## 1. What is this approach?
A graph G = (V, E). Represent it as an **adjacency list** (`dict[node] → list of neighbours`), adjacency matrix, or
implicitly (grid cells, word transformations). **BFS** explores level by level with a queue; **DFS** goes deep with
recursion or a stack. Both need a **visited** set when cycles exist.

## 2. Why was this approach developed?
Networks, dependencies, maps, grids and state spaces are all graphs. BFS/DFS visit every reachable node in O(V + E),
which answers reachability, components, shortest unweighted paths, cycles and bipartiteness.

## 3. What type of problems require it?
Islands/regions, flood fill, path existence, rotting oranges (multi-source BFS), word ladder, bipartite check,
surrounded regions, pacific-atlantic flow, clone graph.

## 4. How to identify it from problem statements?
Objects connected by relationships: cities & roads, cells & neighbours, words & one-letter changes, courses &
prerequisites, people & friendships.

## 5. What clues indicate this pattern?
"connected", "reachable", "islands", "regions", "neighbours", "minimum number of steps/moves/transformations"
(→ BFS), "all paths" (→ DFS/backtracking).

## 6. Brute-force approach
Try every path (exponential), or repeatedly scan the grid for changes until stable.

## 7. Optimized approach
| Question | Use |
|---|---|
| Shortest path, unweighted | **BFS** |
| Spread from many sources simultaneously | **multi-source BFS** |
| Count components / flood fill | DFS or BFS from each unvisited node |
| Explore all paths / backtracking | DFS |
| Cycle in directed graph | DFS with 3 colours or Kahn's algorithm |
| "Can X reach any target" for all X | search **backwards** from the targets |

## 8. Alternative approaches
Union-Find for components (especially with dynamic edges), Dijkstra for weighted shortest paths, bidirectional BFS
for large implicit graphs.

## 9. Comparison of approaches

| | BFS | DFS |
|---|---|---|
| Data structure | queue (deque) | stack / recursion |
| Shortest path (unweighted) | ✅ | ❌ |
| Memory | O(width) | O(depth) |
| Natural for | levels, distances | components, cycles, paths, topological order |

## 10. Time complexity
O(V + E); grids O(m·n).

## 11. Space complexity
O(V) for visited + queue/stack.

## 12. Python implementation
```python
from collections import defaultdict, deque

def build(edges, directed=False):
    g = defaultdict(list)
    for a, b in edges:
        g[a].append(b)
        if not directed:
            g[b].append(a)
    return g

def bfs_dist(g, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in dist:              # mark when ENQUEUING
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

def count_components(n, g):
    seen, count = set(), 0
    for s in range(n):
        if s in seen:
            continue
        count += 1
        stack = [s]; seen.add(s)
        while stack:
            u = stack.pop()
            for v in g[u]:
                if v not in seen:
                    seen.add(v); stack.append(v)
    return count
```

## 13. Detailed dry run
Rotting oranges [[2,1,1],[1,1,0],[0,1,1]]: minute 0 queue {(0,0)}; minute 1 rots (0,1),(1,0); minute 2 rots
(0,2),(1,1); minute 3 rots (2,1); minute 4 rots (2,2). Fresh = 0 → answer 4.

## 14. Edge cases
Disconnected graphs, self-loops, isolated nodes, nodes absent from the edge list, start == target, grids of size 1.

## 15. Common mistakes
- Marking visited when dequeuing instead of enqueuing (nodes enqueued many times).
- Using DFS for shortest paths.
- Recursion depth overflow on large grids (use iterative BFS/DFS).
- Forgetting both directions for undirected edges.

## 16. When NOT to use this approach
Weighted shortest paths (Dijkstra/Bellman-Ford), dynamic connectivity with many unions (Union-Find).

## 17. Interview tips
Say how you represent the graph and why. For grids, define DIRS and bounds check helper. Always state O(V + E).

## 18. Practice problems
GRA-001, GRA-002, GRA-003, GRA-004, GRA-008, GRA-012, GRA-014, GRA-015, GRA-016, BKT-011.
