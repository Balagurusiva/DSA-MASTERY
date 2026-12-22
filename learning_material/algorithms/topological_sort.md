# Topological Sort

> Order the nodes of a directed acyclic graph so every edge points forward — the order to do tasks with dependencies.

## 1. What is this approach?
A topological order lists nodes so that for every edge u → v, u comes before v. It exists if and only if the graph
has no directed cycle.

## 2. Why was this approach developed?
Scheduling with prerequisites (courses, build systems, spreadsheets) needs a valid execution order and a way to
detect impossible (circular) dependencies.

## 3. What type of problems require it?
Course schedule I/II, alien dictionary, task ordering, detecting cycles in directed graphs, DP on DAGs (process
states in topological order), longest path in a DAG.

## 4. How to identify it from problem statements?
"prerequisite", "depends on", "must happen before", "order of tasks", "is it possible to finish", "build order".

## 5. What clues indicate this pattern?
Directed relationships + ordering/feasibility question.

## 6. Brute-force approach
Try all n! orderings and check constraints.

## 7. Optimized approach
**Kahn's algorithm (BFS):**
1. Compute in-degrees.
2. Queue all nodes with in-degree 0 (no remaining prerequisites).
3. Pop a node, append to the order, decrement its neighbours' in-degrees; enqueue those reaching 0.
4. If the order contains all nodes → valid; otherwise a cycle exists.

## 8. Alternative approaches
**DFS post-order:** a node finishes after all its descendants; reversed finishing order is topological. Detect
cycles with colours (white = unvisited, grey = in current path, black = done): reaching a grey node = cycle.

## 9. Comparison of approaches

| | Kahn (BFS) | DFS post-order |
|---|---|---|
| Cycle detection | order shorter than n | grey → grey edge |
| Lexicographically smallest order | use a min-heap instead of queue | harder |
| Recursion | none | yes (depth risk) |

## 10. Time complexity
O(V + E).

## 11. Space complexity
O(V + E).

## 12. Python implementation
```python
from collections import deque

def topo_order(n, edges):                 # edges: (u, v) meaning u before v
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        graph[u].append(v)
        indeg[v] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else []   # [] means a cycle
```

## 13. Detailed dry run
n = 4, edges 0→1, 0→2, 1→3, 2→3. In-degrees [0, 1, 1, 2]. Queue [0] → order [0], indeg [–, 0, 0, 2] → queue
[1, 2] → pop 1 (indeg 3 = 1) → pop 2 (indeg 3 = 0) → queue [3] → order [0, 1, 2, 3].

## 14. Edge cases
No edges (any order), self-loop (cycle), disconnected components, duplicate edges (count in-degree carefully).

## 15. Common mistakes
- Reversing the edge direction for "[a, b] means b before a".
- Forgetting to check `len(order) == n`.
- Using an undirected visited set for cycle detection in directed graphs.

## 16. When NOT to use this approach
Undirected graphs (use union-find/DFS for cycles) or when no ordering is asked.

## 17. Interview tips
Define the edge direction explicitly before coding. Mention both Kahn and DFS and why you chose one.

## 18. Practice problems
GRA-005, GRA-006, DPR-017.
