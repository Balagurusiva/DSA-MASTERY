# Shortest Paths: Dijkstra & Bellman-Ford

> Weighted shortest paths: Dijkstra greedily finalises the closest node (non-negative weights); Bellman-Ford relaxes all edges in rounds (negatives, hop limits).

## 1. What is this approach?
- **BFS**: unweighted graphs (every edge costs 1).
- **Dijkstra**: non-negative weights; a min-heap always expands the closest unfinished node.
- **Bellman-Ford**: relax every edge V − 1 times; handles negative weights and "at most k edges" limits.
- **Floyd–Warshall**: all pairs, O(V³), small V.

## 2. Why was this approach developed?
With weights, the path with the fewest edges isn't necessarily the cheapest, so BFS fails. Dijkstra generalises BFS
by processing nodes in order of distance rather than hop count.

## 3. What type of problems require it?
Network delay time, cheapest flights with k stops, path with minimum effort/maximum probability, swim in rising
water, routing.

## 4. How to identify it from problem statements?
"minimum cost/time/distance" between nodes with edge **weights**.

## 5. What clues indicate this pattern?
Edges `[u, v, w]`, "travel time", "cost", "price", "probability"; "at most k stops" → Bellman-Ford layering.

## 6. Brute-force approach
Enumerate all paths (exponential).

## 7. Optimized approach
Dijkstra with lazy deletion:
1. heap = [(0, source)], dist = {}.
2. Pop (d, u). If u already finalised, skip (stale entry).
3. Finalise dist[u] = d; push (d + w, v) for each edge.
Why it works: with non-negative weights, the smallest tentative distance can't be improved by going through
farther nodes.

## 8. Alternative approaches
Bellman-Ford (negatives / hop limits), 0-1 BFS with a deque (weights 0/1), Floyd–Warshall (all pairs), A* (with a
heuristic).

## 9. Comparison of approaches

| Algorithm | Weights | Time | Use when |
|---|---|---|---|
| BFS | all 1 | O(V + E) | unweighted |
| 0-1 BFS | 0 or 1 | O(V + E) | binary weights |
| Dijkstra | ≥ 0 | O(E log V) | general non-negative |
| Bellman-Ford | any | O(V·E) | negatives, ≤ k edges |
| Floyd–Warshall | any | O(V³) | all pairs, V ≤ 400 |

## 10. Time complexity
Dijkstra O((V + E) log V); Bellman-Ford O(V·E) or O(k·E) with a hop limit.

## 11. Space complexity
O(V + E).

## 12. Python implementation
```python
import heapq
from collections import defaultdict

def dijkstra(n, edges, src):
    g = defaultdict(list)
    for u, v, w in edges:
        g[u].append((v, w))
    dist = {}
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if u in dist:
            continue
        dist[u] = d
        for v, w in g[u]:
            if v not in dist:
                heapq.heappush(heap, (d + w, v))
    return dist

def bellman_ford_k(n, edges, src, k):          # at most k edges
    cost = [float('inf')] * n
    cost[src] = 0
    for _ in range(k):
        nxt = cost[:]                          # copy → one more edge per round
        for u, v, w in edges:
            nxt[v] = min(nxt[v], cost[u] + w)
        cost = nxt
    return cost
```

## 13. Detailed dry run
Edges 2→1 (1), 2→3 (1), 3→4 (1), source 2: pop (0, 2) → push (1, 1), (1, 3); pop (1, 1); pop (1, 3) → push (2, 4);
pop (2, 4). dist = {2: 0, 1: 1, 3: 1, 4: 2} → network delay = 2.

## 14. Edge cases
Unreachable nodes, multiple edges between the same pair, zero-weight edges, source == target, 1-indexed nodes.

## 15. Common mistakes
- Using Dijkstra with negative weights.
- Not skipping stale heap entries (correct but slow), or marking visited when pushing (incorrect).
- Bellman-Ford with a hop limit without copying the array each round.

## 16. When NOT to use this approach
Unweighted graphs (BFS is simpler), negative cycles (no shortest path exists).

## 17. Interview tips
Explain the greedy invariant of Dijkstra and why negatives break it. For "k stops", immediately mention
Bellman-Ford or BFS by levels.

## 18. Practice problems
GRA-009, GRA-013, GRA-014, GRA-012.
