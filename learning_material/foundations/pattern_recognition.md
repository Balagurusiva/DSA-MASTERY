# Pattern Recognition Guide

> How to go from an unfamiliar problem statement to a shortlist of candidate approaches in under two minutes.

## The core idea

Problems are stories wrapped around a small number of structures. "Koko eating bananas", "shipping packages" and
"splitting an array" are the *same* problem (binary search on the answer). Recognition means stripping away the
story and asking: **what is the input shape, what is being asked, and what are the limits?**

## Step 1 — Read the constraints first

| n up to | Target complexity | Typical approaches |
|---|---|---|
| ≤ 10–12 | O(n!) or O(2ⁿ·n) | Backtracking, permutations, bitmask brute force |
| ≤ 20–25 | O(2ⁿ) | Subsets, bitmask DP, meet in the middle |
| ≤ 100–500 | O(n³) | Interval DP, Floyd–Warshall, triple loops |
| ≤ 1,000–5,000 | O(n²) | 2D DP, all pairs, nested loops |
| ≤ 10⁵–10⁶ | O(n log n) or O(n) | Sorting, heaps, binary search, two pointers, sliding window, hashing, prefix sums |
| ≤ 10⁹+ (value, not size) | O(log n) or O(1) | Binary search on answer, math, bit tricks |

## Step 2 — Match the clues

| Clue in the problem | Strong candidates |
|---|---|
| "pair / two numbers that sum to", "seen before", "duplicate", "count occurrences" | Hashing, frequency counting |
| **sorted** array, "pair", "triplet", "closest" | Two pointers, binary search |
| "contiguous subarray / substring", "longest/shortest window", "at most K" | Sliding window |
| subarray **sum** with negatives, "sum equals K", many range-sum queries | Prefix sum (+ hash map) |
| "maximum subarray sum/product" | Kadane |
| "add v to every element in [l, r]" many times | Difference array |
| sorted / rotated / "find first/last", O(log n) required | Binary search |
| "minimize the maximum", "minimum capacity/speed/days such that" | Binary search on answer |
| "next greater/smaller", "span", "histogram", "how many days until" | Monotonic stack |
| "max/min of every window of size k" | Monotonic deque |
| matching brackets, nested structure, "undo", evaluate expression | Stack |
| linked list, cycle, middle, k-th from end | Fast & slow pointers, dummy head |
| "all combinations / subsets / permutations", "generate all" | Backtracking |
| tree, "path", "depth", "ancestor" | Tree DFS (post-order for subtree info) |
| "level", "nearest", "minimum steps", unweighted shortest path | BFS |
| grid of cells, "islands", "regions", "connected" | Graph DFS/BFS, Union-Find |
| dependencies, prerequisites, ordering | Topological sort |
| weighted shortest path, non-negative weights | Dijkstra |
| "connect all with minimum cost" | Minimum spanning tree |
| dynamic connectivity, "are x and y connected", merging groups | Union-Find |
| "k largest/smallest/most frequent", "median of stream", "merge k sorted" | Heap |
| prefixes of words, autocomplete, many words searched in text/grid | Trie |
| intervals, meetings, overlapping ranges | Sort by start/end + sweep |
| "number of ways", "minimum cost", "can you reach", choices that affect the future | Dynamic programming |
| a local choice that never needs revisiting (provably) | Greedy |
| "appears twice except one", XOR, powers of two, subsets of ≤ 20 items | Bit manipulation |

## Step 3 — Ask the four structural questions

1. **What is the input shape?** Array, string, grid, tree, graph, intervals, stream?
2. **What is asked?** Existence (bool), count, optimum (min/max), construction (all solutions)?
   - *All solutions* → backtracking. *Count/optimum with choices* → DP. *Existence/shortest* → BFS/search.
3. **Is there order to exploit?** Sorted input → pointers/binary search. Can I sort without losing information?
4. **Is there monotonicity?** If a window is invalid, is every larger window invalid? If capacity X works, does X+1
   work? Monotonicity unlocks sliding windows and binary search.

## Step 4 — Shortlist, then test against the brute force

Write down 2–3 candidates. For each, ask: *does it remove the waste in my brute force?* Choose the simplest one
that meets the complexity target from Step 1.

## Common confusions

| Looks like | But actually | Tell-tale difference |
|---|---|---|
| Sliding window | Prefix sum + hash map | Negative numbers break window monotonicity |
| Greedy | DP | A counter-example exists where the local best choice loses (coin change [1,3,4], amount 6) |
| DFS | BFS | "Minimum number of steps" in an unweighted graph needs BFS |
| Backtracking | DP | Only the *count/optimum* is needed and states repeat → DP |
| Two pointers | Hash map | Unsorted input and you need original indices |
| Heap | Sorting | Data arrives as a stream or only k items matter |

## Practice

Use **Mock Interview → Pattern identification** regularly. The pattern is hidden; you must name it before solving.
Your recognition accuracy is tracked on the dashboard — it is the single best predictor of interview performance.
