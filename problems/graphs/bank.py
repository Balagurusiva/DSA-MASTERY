"""Graphs: grid & adjacency-list BFS/DFS, topological sort, union-find, shortest paths, MST."""

PROBLEMS = [
    {
        "id": "GRA-001", "title": "Number of Islands", "difficulty": "Medium",
        "pattern": "Graph DFS", "also": ["Graph BFS", "Union Find", "Matrix Traversal"], "data_structure": "Grid Graph",
        "prerequisites": ["Recursion", "Matrix Traversal"], "minutes": 20,
        "outcome": "Count connected components in a grid by flood-filling each unvisited land cell.",
        "source": "Classic (LeetCode 200)",
        "description": "Given a grid of '1' (land) and '0' (water), return the number of islands (4-directionally connected land groups).",
        "io": "Input: grid (list[list[str]]). Output: int.",
        "constraints": "1 <= m, n <= 300",
        "hints": ["Each time you find unvisited land, that's a new island — then mark its whole island visited."],
        "function": "num_islands",
        "signature": "def num_islands(grid: list[list[str]]) -> int:",
        "tests": [[[[["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]]], 1],
                  [[[["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]], 3],
                  [[[["0"]]], 0]],
        "approaches": [
            {"name": "BFS flood fill", "idea": "Iterative — no recursion-depth risk.", "time": "O(m·n)", "space": "O(min(m, n)) queue",
             "code": """from collections import deque

def num_islands(grid):
    m, n = len(grid), len(grid[0])
    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] != '1':
                continue
            count += 1
            grid[r][c] = '0'
            q = deque([(r, c)])
            while q:
                x, y = q.popleft()
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == '1':
                        grid[nx][ny] = '0'
                        q.append((nx, ny))
    return count"""},
            {"name": "DFS flood fill", "idea": "Recursive sink.", "time": "O(m·n)", "space": "O(m·n) worst recursion"},
            {"name": "Union-Find", "idea": "Union adjacent land; count roots.", "time": "O(m·n·α)", "space": "O(m·n)"},
        ],
        "comparison": "BFS and DFS are equivalent here; BFS avoids Python's recursion limit on huge grids. "
                      "Union-Find shines when land is added dynamically (Number of Islands II).",
        "key_insight": "Grid = implicit graph; cells are nodes, neighbours are edges.",
        "edge_cases": ["All water", "All land", "Mark visited when ENQUEUING, not when dequeuing"],
    },
    {
        "id": "GRA-002", "title": "Flood Fill", "difficulty": "Easy",
        "pattern": "Graph DFS", "also": ["Matrix Traversal"], "data_structure": "Grid Graph",
        "prerequisites": ["Recursion"], "minutes": 10,
        "outcome": "Basic grid DFS with a same-colour guard.",
        "source": "Classic (LeetCode 733)",
        "description": "Starting at (sr, sc), recolour that pixel and all 4-connected pixels of the same original colour to `color`. Return the image.",
        "io": "Input: image, sr, sc, color. Output: image.",
        "constraints": "1 <= m, n <= 50",
        "hints": ["If the start already has `color`, return immediately — otherwise you'd loop forever."],
        "function": "flood_fill",
        "signature": "def flood_fill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:",
        "tests": [[[[[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2], [[2, 2, 2], [2, 2, 0], [2, 0, 1]]], [[[[0, 0, 0], [0, 0, 0]], 0, 0, 0], [[0, 0, 0], [0, 0, 0]]]],
        "approaches": [
            {"name": "Recursive DFS", "idea": "Recolour and recurse into same-coloured neighbours.", "time": "O(m·n)", "space": "O(m·n)",
             "code": """def flood_fill(image, sr, sc, color):
    start = image[sr][sc]
    if start == color:
        return image
    m, n = len(image), len(image[0])

    def dfs(r, c):
        if 0 <= r < m and 0 <= c < n and image[r][c] == start:
            image[r][c] = color
            dfs(r + 1, c); dfs(r - 1, c); dfs(r, c + 1); dfs(r, c - 1)

    dfs(sr, sc)
    return image"""},
        ],
        "key_insight": "The recolouring itself acts as the visited marker.",
        "edge_cases": ["New colour equals old colour"],
    },
    {
        "id": "GRA-003", "title": "Path Exists in Graph", "difficulty": "Easy",
        "pattern": "Graph BFS", "also": ["Graph DFS", "Union Find"], "data_structure": "Graph (adjacency list)",
        "prerequisites": ["Queue", "HashMap"], "minutes": 15,
        "outcome": "Build an adjacency list from an edge list and run BFS with a visited set.",
        "source": "Classic (LeetCode 1971)",
        "description": "An undirected graph has n nodes (0..n-1) and `edges`. Return True if there is a path from `source` to `destination`.",
        "io": "Input: n, edges, source, destination. Output: bool.",
        "constraints": "1 <= n <= 2·10^5",
        "hints": ["adjacency = defaultdict(list); add both directions for undirected edges."],
        "function": "valid_path",
        "signature": "def valid_path(n: int, edges: list[list[int]], source: int, destination: int) -> bool:",
        "tests": [[[3, [[0, 1], [1, 2], [2, 0]], 0, 2], True], [[6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5], False], [[1, [], 0, 0], True]],
        "approaches": [
            {"name": "BFS", "idea": "Standard traversal from source.", "time": "O(V + E)", "space": "O(V + E)",
             "code": """from collections import defaultdict, deque

def valid_path(n, edges, source, destination):
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    seen = {source}
    q = deque([source])
    while q:
        node = q.popleft()
        if node == destination:
            return True
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return False"""},
        ],
        "key_insight": "Edge list → adjacency list is step one of almost every graph problem.",
        "edge_cases": ["source == destination", "Disconnected graph"],
    },
    {
        "id": "GRA-004", "title": "Rotting Oranges", "difficulty": "Medium",
        "pattern": "Graph BFS", "also": ["Matrix Traversal"], "data_structure": "Queue",
        "prerequisites": ["GRA-001"], "minutes": 20,
        "outcome": "Multi-source BFS: start the queue with ALL sources; BFS layers = minutes.",
        "source": "Classic (LeetCode 994)",
        "description": "In a grid, 0 = empty, 1 = fresh orange, 2 = rotten. Each minute, fresh oranges adjacent to rotten "
                       "ones rot. Return the minutes until no fresh orange remains, or -1 if impossible.",
        "io": "Input: grid (list[list[int]]). Output: int.",
        "constraints": "1 <= m, n <= 10",
        "hints": ["All rotten oranges spread simultaneously → put them all in the queue at time 0."],
        "function": "oranges_rotting",
        "signature": "def oranges_rotting(grid: list[list[int]]) -> int:",
        "tests": [[[[[2, 1, 1], [1, 1, 0], [0, 1, 1]]], 4], [[[[2, 1, 1], [0, 1, 1], [1, 0, 1]]], -1], [[[[0, 2]]], 0]],
        "approaches": [
            {"name": "Multi-source BFS", "idea": "Process level by level; count fresh oranges.", "time": "O(m·n)", "space": "O(m·n)",
             "code": """from collections import deque

def oranges_rotting(grid):
    m, n = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while q and fresh:
        minutes += 1
        for _ in range(len(q)):
            r, c = q.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
    return -1 if fresh else minutes"""},
        ],
        "key_insight": "Simultaneous spreading from many sources = one BFS with many starting nodes.",
        "edge_cases": ["No fresh oranges (0)", "Unreachable fresh orange (-1)"],
    },
    {
        "id": "GRA-005", "title": "Course Schedule (Can Finish?)", "difficulty": "Medium",
        "pattern": "Topological Sort", "also": ["Graph DFS"], "data_structure": "Directed Graph",
        "prerequisites": ["GRA-003"], "minutes": 25,
        "outcome": "Detect cycles in a directed graph with Kahn's algorithm (in-degrees).",
        "source": "Classic (LeetCode 207)",
        "description": "There are `num_courses` courses; prerequisites[i] = [a, b] means take b before a. Return True if all courses can be finished.",
        "io": "Input: num_courses (int), prerequisites (list of [a, b]). Output: bool.",
        "constraints": "1 <= num_courses <= 2000",
        "hints": ["Possible iff the dependency graph has no cycle.",
                  "Kahn: repeatedly take courses with in-degree 0; if you take all, no cycle."],
        "function": "can_finish",
        "signature": "def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:",
        "tests": [[[2, [[1, 0]]], True], [[2, [[1, 0], [0, 1]]], False], [[3, []], True], [[4, [[1, 0], [2, 1], [3, 2], [1, 3]]], False]],
        "approaches": [
            {"name": "Kahn's algorithm (BFS)", "idea": "Peel off zero in-degree nodes.", "time": "O(V + E)", "space": "O(V + E)",
             "code": """from collections import deque

def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indeg = [0] * num_courses
    for a, b in prerequisites:
        graph[b].append(a)
        indeg[a] += 1
    q = deque(i for i in range(num_courses) if indeg[i] == 0)
    taken = 0
    while q:
        node = q.popleft()
        taken += 1
        for nxt in graph[node]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return taken == num_courses"""},
            {"name": "DFS with 3 colours", "idea": "A back-edge to a 'visiting' node is a cycle.", "time": "O(V + E)", "space": "O(V + E)"},
        ],
        "key_insight": "Dependencies → directed graph → topological order exists iff no cycle.",
        "edge_cases": ["Self-dependency", "Disconnected components"],
    },
    {
        "id": "GRA-006", "title": "Course Schedule Order", "difficulty": "Medium",
        "pattern": "Topological Sort", "data_structure": "Directed Graph",
        "prerequisites": ["GRA-005"], "minutes": 20,
        "outcome": "Output a topological order (any valid one).",
        "source": "Classic (LeetCode 210)",
        "description": "Return an order to take all courses (any valid order), or [] if impossible.",
        "io": "Input: num_courses, prerequisites. Output: list[int].",
        "constraints": "1 <= num_courses <= 2000",
        "hints": ["Same as Kahn's algorithm, but record the order nodes are removed."],
        "function": "find_order",
        "check": "def check(args, result, expected):\n    n, prereq = args\n    if expected == []:\n        return result == []\n    if sorted(result) != list(range(n)):\n        return False\n    pos = {c: i for i, c in enumerate(result)}\n    return all(pos[b] < pos[a] for a, b in prereq)",
        "signature": "def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:",
        "tests": [[[2, [[1, 0]]], [0, 1]], [[4, [[1, 0], [2, 0], [3, 1], [3, 2]]], [0, 1, 2, 3]], [[1, []], [0]], [[2, [[0, 1], [1, 0]]], []]],
        "approaches": [
            {"name": "Kahn's algorithm", "idea": "Removal order is a topological order.", "time": "O(V + E)", "space": "O(V + E)",
             "code": """from collections import deque

def find_order(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indeg = [0] * num_courses
    for a, b in prerequisites:
        graph[b].append(a)
        indeg[a] += 1
    q = deque(i for i in range(num_courses) if indeg[i] == 0)
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return order if len(order) == num_courses else []"""},
            {"name": "DFS post-order reversed", "idea": "Reverse of finishing order.", "time": "O(V + E)", "space": "O(V + E)"},
        ],
        "key_insight": "Topological order = valid execution order of dependencies.",
        "edge_cases": ["Cycle → []", "Multiple valid answers"],
    },
    {
        "id": "GRA-007", "title": "Number of Provinces", "difficulty": "Medium",
        "pattern": "Union Find", "also": ["Graph DFS"], "data_structure": "Disjoint Set Union",
        "prerequisites": ["GRA-003"], "minutes": 20,
        "outcome": "Implement union-find with path compression and union by size.",
        "source": "Classic (LeetCode 547)",
        "description": "`is_connected` is an n×n adjacency matrix of an undirected graph. Return the number of connected components.",
        "io": "Input: is_connected (list[list[int]]). Output: int.",
        "constraints": "1 <= n <= 200",
        "hints": ["Start with n components; every successful union reduces the count by one."],
        "function": "find_circle_num",
        "signature": "def find_circle_num(is_connected: list[list[int]]) -> int:",
        "tests": [[[[[1, 1, 0], [1, 1, 0], [0, 0, 1]]], 2], [[[[1, 0, 0], [0, 1, 0], [0, 0, 1]]], 3], [[[[1]]], 1]],
        "approaches": [
            {"name": "DFS components", "idea": "Count DFS launches.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Union-Find", "idea": "Union every connected pair.", "time": "O(n² α(n))", "space": "O(n)",
             "code": """def find_circle_num(is_connected):
    n = len(is_connected)
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]   # path halving
            x = parent[x]
        return x

    components = n
    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j]:
                ri, rj = find(i), find(j)
                if ri != rj:
                    if size[ri] < size[rj]:
                        ri, rj = rj, ri
                    parent[rj] = ri
                    size[ri] += size[rj]
                    components -= 1
    return components"""},
        ],
        "key_insight": "Connectivity questions on a fixed set of edges → DFS or DSU; dynamic edges → DSU.",
        "edge_cases": ["Single node"],
    },
    {
        "id": "GRA-008", "title": "Pacific Atlantic Water Flow", "difficulty": "Medium",
        "pattern": "Graph DFS", "also": ["Graph BFS", "Matrix Traversal"], "data_structure": "Grid Graph",
        "prerequisites": ["GRA-001"], "minutes": 30,
        "outcome": "Reverse the direction of search: start from the targets (oceans) and climb uphill.",
        "source": "Classic (LeetCode 417)",
        "description": "Water flows from a cell to neighbours with height <= its own. The Pacific touches the top and left "
                       "edges, the Atlantic the bottom and right. Return all cells [r, c] that can reach both oceans. Any order.",
        "io": "Input: heights (list[list[int]]). Output: list of [r, c].",
        "constraints": "1 <= m, n <= 200",
        "hints": ["Searching from every cell is O((mn)²).",
                  "Instead, from each ocean's border, walk to neighbours with height >= current. Intersect the two reachable sets."],
        "function": "pacific_atlantic", "compare": "unordered",
        "signature": "def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:",
        "tests": [[[[[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]],
                   [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]], [[[[1]]], [[0, 0]]]],
        "approaches": [
            {"name": "Reverse DFS from both oceans", "idea": "Two reachability sets.", "time": "O(m·n)", "space": "O(m·n)",
             "code": """def pacific_atlantic(heights):
    m, n = len(heights), len(heights[0])

    def reach(starts):
        seen = set(starts)
        stack = list(starts)
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen
                        and heights[nr][nc] >= heights[r][c]):
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific = reach([(0, c) for c in range(n)] + [(r, 0) for r in range(m)])
    atlantic = reach([(m - 1, c) for c in range(n)] + [(r, n - 1) for r in range(m)])
    return [list(cell) for cell in pacific & atlantic]"""},
        ],
        "key_insight": "'Can X reach any target?' for all X → search backwards from the targets once.",
        "edge_cases": ["Single cell", "Flat grid"],
    },
    {
        "id": "GRA-009", "title": "Network Delay Time", "difficulty": "Medium",
        "pattern": "Shortest Path", "data_structure": "Weighted Graph + Heap",
        "prerequisites": ["Heap", "GRA-003"], "minutes": 25,
        "outcome": "Implement Dijkstra's algorithm with a heap and lazy deletion.",
        "source": "Classic (LeetCode 743)",
        "description": "times[i] = [u, v, w] is a directed edge taking w time. A signal starts at node k (nodes are 1..n). "
                       "Return the time for all nodes to receive it, or -1 if some never do.",
        "io": "Input: times, n, k. Output: int.",
        "constraints": "1 <= n <= 100; weights >= 0",
        "hints": ["Non-negative weights → Dijkstra.", "Answer = max over shortest distances."],
        "function": "network_delay_time",
        "signature": "def network_delay_time(times: list[list[int]], n: int, k: int) -> int:",
        "tests": [[[[[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2], 2], [[[[1, 2, 1]], 2, 1], 1], [[[[1, 2, 1]], 2, 2], -1]],
        "approaches": [
            {"name": "Bellman-Ford", "idea": "Relax all edges n-1 times.", "time": "O(V·E)", "space": "O(V)"},
            {"name": "Dijkstra with heap", "idea": "Pop the closest unfinalised node.", "time": "O(E log V)", "space": "O(V + E)",
             "code": """import heapq
from collections import defaultdict

def network_delay_time(times, n, k):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    dist = {}
    heap = [(0, k)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:
            continue            # stale entry
        dist[node] = d
        for nxt, w in graph[node]:
            if nxt not in dist:
                heapq.heappush(heap, (d + w, nxt))
    return max(dist.values()) if len(dist) == n else -1"""},
        ],
        "comparison": "Dijkstra is greedy: the closest unfinished node can't be improved later because weights are "
                      "non-negative. With negative weights, use Bellman-Ford.",
        "key_insight": "Weighted shortest path with non-negative weights → Dijkstra.",
        "edge_cases": ["Unreachable node", "Cycles"],
    },
    {
        "id": "GRA-010", "title": "Redundant Connection", "difficulty": "Medium",
        "pattern": "Union Find", "data_structure": "Disjoint Set Union",
        "prerequisites": ["GRA-007"], "minutes": 20,
        "outcome": "Detect the first edge that joins two already-connected nodes.",
        "source": "Classic (LeetCode 684)",
        "description": "A tree with n nodes (1..n) had one extra edge added. Return the edge that can be removed to restore "
                       "a tree; if several, return the one appearing last in `edges`.",
        "io": "Input: edges (list of [a, b]). Output: [a, b].",
        "constraints": "3 <= n <= 1000",
        "hints": ["Add edges one by one; the first edge whose endpoints already share a root creates the cycle."],
        "function": "find_redundant_connection",
        "signature": "def find_redundant_connection(edges: list[list[int]]) -> list[int]:",
        "tests": [[[[[1, 2], [1, 3], [2, 3]]], [2, 3]], [[[[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]], [1, 4]]],
        "approaches": [
            {"name": "DFS per edge", "idea": "Check connectivity before adding each edge.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Union-Find", "idea": "Union fails → redundant.", "time": "O(n α(n))", "space": "O(n)",
             "code": """def find_redundant_connection(edges):
    parent = list(range(len(edges) + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra == rb:
            return [a, b]
        parent[ra] = rb"""},
        ],
        "key_insight": "Union-Find detects cycles in undirected graphs incrementally.",
        "edge_cases": ["Cycle includes the last edge"],
    },
    {
        "id": "GRA-011", "title": "Min Cost to Connect All Points", "difficulty": "Medium",
        "pattern": "Minimum Spanning Tree", "also": ["Union Find"], "data_structure": "Weighted Graph",
        "prerequisites": ["GRA-007", "Heap"], "minutes": 30,
        "outcome": "Apply Prim's (dense graphs) or Kruskal's (sorted edges + DSU) MST algorithms.",
        "source": "Classic (LeetCode 1584)",
        "description": "Connect all `points` with minimum total Manhattan distance |x1-x2| + |y1-y2|. Return the minimum cost.",
        "io": "Input: points (list[[x, y]]). Output: int.",
        "constraints": "1 <= n <= 1000",
        "hints": ["This is a minimum spanning tree on a complete graph.",
                  "Prim's O(n²) without a heap is ideal for dense graphs."],
        "function": "min_cost_connect_points",
        "signature": "def min_cost_connect_points(points: list[list[int]]) -> int:",
        "tests": [[[[[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]], 20], [[[[3, 12], [-2, 5], [-4, 1]]], 18], [[[[0, 0]]], 0]],
        "approaches": [
            {"name": "Kruskal", "idea": "Sort all O(n²) edges, union cheapest first.", "time": "O(n² log n)", "space": "O(n²)"},
            {"name": "Prim (array version)", "idea": "Grow the tree; track min distance to it.", "time": "O(n²)", "space": "O(n)",
             "code": """def min_cost_connect_points(points):
    n = len(points)
    in_tree = [False] * n
    dist = [float('inf')] * n
    dist[0] = 0
    total = 0
    for _ in range(n):
        u = min((i for i in range(n) if not in_tree[i]), key=dist.__getitem__)
        in_tree[u] = True
        total += dist[u]
        ux, uy = points[u]
        for v in range(n):
            if not in_tree[v]:
                d = abs(ux - points[v][0]) + abs(uy - points[v][1])
                if d < dist[v]:
                    dist[v] = d
    return total"""},
        ],
        "comparison": "Kruskal is natural with an edge list; Prim with a distance array is better for complete graphs "
                      "where E = O(n²). Both rely on the cut property.",
        "key_insight": "Cut property: the cheapest edge crossing any cut belongs to some MST.",
        "edge_cases": ["Single point"],
    },
    {
        "id": "GRA-012", "title": "Word Ladder Length", "difficulty": "Hard",
        "pattern": "Graph BFS", "data_structure": "Implicit Graph",
        "prerequisites": ["GRA-003"], "minutes": 35,
        "outcome": "Model words as nodes with one-letter edges; BFS gives the shortest transformation.",
        "source": "Classic (LeetCode 127)",
        "description": "Transform `begin_word` into `end_word` changing one letter at a time; every intermediate word must "
                       "be in `word_list`. Return the number of words in the shortest sequence (including both ends), or 0.",
        "io": "Input: begin_word, end_word (str), word_list (list[str]). Output: int.",
        "constraints": "1 <= len(word) <= 10; 1 <= len(word_list) <= 5000",
        "hints": ["Shortest path in an unweighted graph → BFS.",
                  "Generate neighbours by trying all 26 letters at each position (or use '*' patterns)."],
        "function": "ladder_length",
        "signature": "def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:",
        "tests": [[["hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]], 5], [["hit", "cog", ["hot", "dot", "dog", "lot", "log"]], 0], [["a", "c", ["a", "b", "c"]], 2]],
        "approaches": [
            {"name": "BFS with letter substitution", "idea": "Remove words from the set when visited.", "time": "O(N · L · 26)", "space": "O(N)",
             "code": """from collections import deque
import string

def ladder_length(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words:
        return 0
    q = deque([(begin_word, 1)])
    while q:
        word, steps = q.popleft()
        if word == end_word:
            return steps
        for i in range(len(word)):
            for ch in string.ascii_lowercase:
                nxt = word[:i] + ch + word[i + 1:]
                if nxt in words:
                    words.remove(nxt)
                    q.append((nxt, steps + 1))
    return 0"""},
        ],
        "comparison": "Bidirectional BFS (search from both ends) cuts the explored frontier dramatically for long ladders.",
        "key_insight": "Minimum number of steps with unit cost → BFS on an implicit graph.",
        "edge_cases": ["end_word not in list"],
    },
    {
        "id": "GRA-013", "title": "Cheapest Flights Within K Stops", "difficulty": "Medium",
        "pattern": "Shortest Path", "also": ["2D DP"], "data_structure": "Weighted Graph",
        "prerequisites": ["GRA-009"], "minutes": 30,
        "outcome": "Use Bellman-Ford limited to k+1 rounds when paths have an edge-count constraint.",
        "source": "Classic (LeetCode 787)",
        "description": "n cities, flights[i] = [from, to, price]. Return the cheapest price from `src` to `dst` using at "
                       "most `k` stops (k+1 flights), or -1.",
        "io": "Input: n, flights, src, dst, k. Output: int.",
        "constraints": "1 <= n <= 100",
        "hints": ["Plain Dijkstra ignores the stop limit.", "Bellman-Ford: each round allows one more edge; copy the array per round."],
        "function": "find_cheapest_price",
        "signature": "def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:",
        "tests": [[[4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1], 700],
                  [[3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1], 200], [[3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0], 500]],
        "approaches": [
            {"name": "Bounded Bellman-Ford", "idea": "k+1 relaxation rounds on a copy.", "time": "O(k · E)", "space": "O(n)",
             "code": """def find_cheapest_price(n, flights, src, dst, k):
    cost = [float('inf')] * n
    cost[src] = 0
    for _ in range(k + 1):
        nxt = cost[:]
        for u, v, p in flights:
            if cost[u] + p < nxt[v]:
                nxt[v] = cost[u] + p
        cost = nxt
    return -1 if cost[dst] == float('inf') else cost[dst]"""},
        ],
        "comparison": "Copying the array each round ensures a round only extends paths by ONE edge — otherwise a round "
                      "could chain several relaxations and break the stop limit.",
        "key_insight": "Constraint on number of edges → layer the relaxation by edge count.",
        "edge_cases": ["k = 0", "Unreachable destination"],
    },
    {
        "id": "GRA-014", "title": "Shortest Path in Binary Matrix", "difficulty": "Medium",
        "pattern": "Graph BFS", "also": ["Matrix Traversal"], "data_structure": "Grid Graph",
        "prerequisites": ["GRA-004"], "minutes": 20,
        "outcome": "BFS shortest path on a grid with 8-directional moves.",
        "source": "Classic (LeetCode 1091)",
        "description": "Return the length (number of cells) of the shortest clear path of 0s from top-left to "
                       "bottom-right in an n×n grid, moving in 8 directions; -1 if none.",
        "io": "Input: grid (list[list[int]]). Output: int.",
        "constraints": "1 <= n <= 100",
        "hints": ["Check the start and end cells are 0 first."],
        "function": "shortest_path_binary_matrix",
        "signature": "def shortest_path_binary_matrix(grid: list[list[int]]) -> int:",
        "tests": [[[[[0, 1], [1, 0]]], 2], [[[[0, 0, 0], [1, 1, 0], [1, 1, 0]]], 4], [[[[1, 0, 0], [1, 1, 0], [1, 1, 0]]], -1], [[[[0]]], 1]],
        "approaches": [
            {"name": "BFS", "idea": "Distance stored with each cell.", "time": "O(n²)", "space": "O(n²)",
             "code": """from collections import deque

def shortest_path_binary_matrix(grid):
    n = len(grid)
    if grid[0][0] or grid[n - 1][n - 1]:
        return -1
    q = deque([(0, 0, 1)])
    grid[0][0] = 1
    while q:
        r, c, d = q.popleft()
        if (r, c) == (n - 1, n - 1):
            return d
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1
                    q.append((nr, nc, d + 1))
    return -1"""},
        ],
        "key_insight": "BFS finds shortest paths when all moves cost the same.",
        "edge_cases": ["Blocked start or end", "1×1 grid"],
    },
    {
        "id": "GRA-015", "title": "Is Graph Bipartite", "difficulty": "Medium",
        "pattern": "Graph BFS", "also": ["Graph DFS"], "data_structure": "Graph (adjacency list)",
        "prerequisites": ["GRA-003"], "minutes": 25,
        "outcome": "Two-colour a graph with BFS; a same-colour edge proves it's not bipartite.",
        "source": "Classic (LeetCode 785)",
        "description": "graph[u] lists the neighbours of node u (undirected, may be disconnected). Return True if nodes can "
                       "be split into two sets with every edge crossing between them.",
        "io": "Input: graph (list[list[int]]). Output: bool.",
        "constraints": "1 <= n <= 100",
        "hints": ["Colour a start node 0; neighbours get 1; their neighbours 0; conflict → False.",
                  "Repeat from every uncoloured node (disconnected graphs)."],
        "function": "is_bipartite",
        "signature": "def is_bipartite(graph: list[list[int]]) -> bool:",
        "tests": [[[[[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]], False], [[[[1, 3], [0, 2], [1, 3], [0, 2]]], True], [[[[], []]], True]],
        "approaches": [
            {"name": "BFS 2-colouring", "idea": "Alternate colours by level.", "time": "O(V + E)", "space": "O(V)",
             "code": """from collections import deque

def is_bipartite(graph):
    color = {}
    for start in range(len(graph)):
        if start in color:
            continue
        color[start] = 0
        q = deque([start])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True"""},
        ],
        "key_insight": "Bipartite ⟺ no odd cycle ⟺ 2-colourable.",
        "edge_cases": ["Disconnected components", "Isolated nodes"],
    },
    {
        "id": "GRA-016", "title": "Surrounded Regions", "difficulty": "Medium",
        "pattern": "Graph DFS", "also": ["Matrix Traversal"], "data_structure": "Grid Graph",
        "prerequisites": ["GRA-008"], "minutes": 25,
        "outcome": "Mark what must survive (border-connected) first; flip everything else.",
        "source": "Classic (LeetCode 130)",
        "description": "In a board of 'X' and 'O', capture all 'O' regions not connected to the border by flipping them "
                       "to 'X'. Modify in place.",
        "io": "Input: board modified in place. Output: None.",
        "constraints": "1 <= m, n <= 200",
        "hints": ["An 'O' survives iff it connects to a border 'O'.", "Mark border-connected 'O's as safe, then flip the rest."],
        "function": "solve_regions", "inplace": True,
        "signature": "def solve_regions(board: list[list[str]]) -> None:",
        "tests": [[[[["X", "X", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "O", "X"], ["X", "O", "X", "X"]]],
                   [["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "O", "X", "X"]]], [[[["X"]]], [["X"]]]],
        "approaches": [
            {"name": "Border DFS + flip", "idea": "Inverse thinking: find survivors.", "time": "O(m·n)", "space": "O(m·n)",
             "code": """def solve_regions(board):
    m, n = len(board), len(board[0])
    stack = [(r, c) for r in range(m) for c in (0, n - 1)] + [(r, c) for r in (0, m - 1) for c in range(n)]
    while stack:
        r, c = stack.pop()
        if 0 <= r < m and 0 <= c < n and board[r][c] == 'O':
            board[r][c] = 'S'
            stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])
    for r in range(m):
        for c in range(n):
            board[r][c] = 'O' if board[r][c] == 'S' else 'X'"""},
        ],
        "key_insight": "When the condition is hard to test directly, compute its complement.",
        "edge_cases": ["All 'O'", "Single row"],
    },
]
