"""Multiple-choice questions for the initial diagnostic and phase checkpoints.

Areas:
  pattern     – identify the right approach from a problem description
  complexity  – reason about time/space cost
  concept     – understand why a technique works / when it fails
"""

from __future__ import annotations

# (phase, area, question, options, answer_index, explanation)
_RAW = [
    # ---------------- Phase 1: method & complexity ----------------
    (1, "complexity", "n ≤ 10^5. Which time complexity is the realistic target?",
     ["O(n^3)", "O(n^2)", "O(n log n)", "O(2^n)"], 2,
     "About 10^8 simple operations fit in ~1s. n^2 = 10^10 is too slow; n log n ≈ 1.7·10^6 is comfortable."),
    (1, "complexity", "n ≤ 20 and you must consider every subset. Is O(2^n · n) acceptable?",
     ["Yes, about 2·10^7 operations", "No, exponential is always too slow", "Only with memoization", "Only in C++"], 0,
     "2^20 ≈ 10^6; times 20 ≈ 2·10^7 — fine. Small n is a hint that exponential search is intended."),
    (1, "complexity", "What is the time complexity of: for i in range(n): for j in range(i, n): work()?",
     ["O(n)", "O(n log n)", "O(n^2)", "O(n^3)"], 2,
     "The inner loop runs n + (n−1) + … + 1 = n(n+1)/2 times → O(n^2)."),
    (1, "complexity", "Appending to a Python list n times costs in total:",
     ["O(n^2) because of resizing", "O(n) amortized", "O(n log n)", "O(1)"], 1,
     "Capacity grows geometrically, so total copying is bounded by a constant times n — amortized O(1) per append."),
    (1, "complexity", "Recursion T(n) = 2T(n/2) + O(n) solves to:",
     ["O(n)", "O(n log n)", "O(n^2)", "O(log n)"], 1,
     "log n levels, O(n) work per level (merge sort)."),
    (1, "concept", "Before coding, what should you do FIRST with a new problem?",
     ["Write the optimal solution", "Restate it, check I/O and constraints, try small examples",
      "Pick a data structure you like", "Look for a similar problem's code"], 1,
     "Understanding + constraints tell you which complexities (and therefore which patterns) are viable."),

    # ---------------- Phase 2: arrays, hashing, prefix sums ----------------
    (2, "pattern", "Count subarrays whose sum equals k; values may be negative. Best approach?",
     ["Sliding window", "Prefix sum + hash map of prefix counts", "Sort + two pointers", "Binary search"], 1,
     "Negatives break the sliding-window monotonicity. prefix[j] − prefix[i] = k → look up prefix − k in a map."),
    (2, "pattern", "Answer many queries 'sum of arr[l..r]' on a fixed array. Best approach?",
     ["Loop each query", "Prefix sums", "Segment tree", "Sorting"], 1,
     "Static array + many range sums → O(n) preprocessing, O(1) per query."),
    (2, "pattern", "Find the maximum sum of a contiguous subarray (values may be negative).",
     ["Kadane's algorithm", "Sliding window of size k", "Sorting", "Prefix sum + hash map"], 0,
     "At each index: extend the previous best subarray or start fresh — Kadane, O(n)."),
    (2, "pattern", "Apply 10^5 updates 'add v to arr[l..r]', then output the final array.",
     ["Loop each range", "Difference array", "Heap", "Binary search"], 1,
     "diff[l] += v, diff[r+1] −= v, then one prefix-sum pass: O(n + q)."),
    (2, "concept", "Why does a hash map make Two Sum O(n)?",
     ["It sorts the numbers", "Looking up the complement target − x is O(1) on average",
      "It removes duplicates", "It uses binary search"], 1,
     "Instead of scanning for the partner, remember what you've seen and ask 'have I seen target − x?' in O(1)."),
    (2, "complexity", "Checking if two strings are anagrams with Counter costs:",
     ["O(n log n)", "O(n)", "O(n^2)", "O(1)"], 1,
     "Building both counters is linear; comparing them is linear in distinct characters."),

    # ---------------- Phase 3: two pointers, sliding window ----------------
    (3, "pattern", "Sorted array; find a pair with sum = target using O(1) extra space.",
     ["Hash set", "Two pointers from both ends", "Sliding window", "Brute force"], 1,
     "Sorted order tells you which pointer to move: too small → move left up; too big → move right down."),
    (3, "pattern", "Longest substring with at most k distinct characters.",
     ["Variable-size sliding window", "Prefix sums", "Binary search", "Stack"], 0,
     "Expand right; when the window becomes invalid (> k distinct), shrink from the left."),
    (3, "concept", "Why can't a plain sliding window solve 'shortest subarray with sum ≥ k' when negatives exist?",
     ["Windows can't shrink", "Shrinking no longer always decreases the sum, so validity isn't monotonic",
      "Hash maps are needed", "It can, nothing changes"], 1,
     "Sliding window needs monotonicity: adding elements moves validity in one direction. Negatives break that."),
    (3, "pattern", "Container with most water: choose two lines maximising area.",
     ["Two pointers, move the shorter line inward", "Sort heights", "Monotonic stack", "DP"], 0,
     "The shorter line limits the area; moving the taller one can't help, so move the shorter."),
    (3, "complexity", "A variable sliding window where each element enters and leaves once runs in:",
     ["O(n^2)", "O(n)", "O(n log n)", "O(k·n)"], 1,
     "Both pointers only move forward → at most 2n pointer moves in total."),

    # ---------------- Phase 4: sorting, binary search ----------------
    (4, "pattern", "Minimum ship capacity to deliver all packages within D days.",
     ["Greedy only", "Binary search on the answer with a feasibility check", "DP", "Heap"], 1,
     "Feasibility is monotonic in capacity: if C works, any C' > C works. Binary search the smallest feasible."),
    (4, "pattern", "Search for a target in a rotated sorted array in O(log n).",
     ["Linear scan", "Binary search; one half is always sorted", "Hash map", "Two pointers"], 1,
     "At each mid, check which half is sorted and whether the target lies in it."),
    (4, "concept", "Binary search requires:",
     ["A sorted array only", "A monotonic predicate over the search space", "Distinct values", "A tree"], 1,
     "Any space where a yes/no condition flips once (false…false true…true) can be binary searched."),
    (4, "concept", "Which sort is stable and guarantees O(n log n) in the worst case?",
     ["Quick sort", "Heap sort", "Merge sort", "Selection sort"], 2,
     "Merge sort is stable with worst-case O(n log n); quick sort's worst case is O(n^2); heap sort isn't stable."),
    (4, "pattern", "Find the first index where a value ≥ x in a sorted list.",
     ["bisect_left", "bisect_right", "index()", "Linear scan"], 0,
     "bisect_left returns the leftmost insertion point — the first element ≥ x."),

    # ---------------- Phase 5: stacks, queues, linked lists ----------------
    (5, "pattern", "For each day, how many days until a warmer temperature?",
     ["Monotonic decreasing stack of indices", "Heap", "Sorting", "Two pointers"], 0,
     "Each new temperature resolves all colder days waiting on the stack: O(n)."),
    (5, "pattern", "Maximum of every window of size k.",
     ["Heap with lazy deletion or monotonic deque", "Sort each window", "Prefix max", "Stack"], 0,
     "A monotonic deque keeps candidates in decreasing order; the front is the window max: O(n)."),
    (5, "pattern", "Detect whether a linked list has a cycle in O(1) space.",
     ["Hash set of nodes", "Fast and slow pointers", "Reverse the list", "Recursion"], 1,
     "If there's a cycle, the fast pointer gains one step per iteration and must meet the slow pointer."),
    (5, "concept", "Why use a dummy head node in linked-list problems?",
     ["Faster traversal", "Removes special cases when the head itself changes", "Saves memory", "Required by Python"], 1,
     "With a dummy, inserting/removing at the head works like any other position."),
    (5, "pattern", "Validate a string of brackets '([]{})'.",
     ["Stack", "Queue", "Counter only", "Two pointers"], 0,
     "The most recent unmatched opener must close first — LIFO."),

    # ---------------- Phase 6: recursion, backtracking ----------------
    (6, "pattern", "Generate all subsets of n ≤ 15 distinct numbers.",
     ["Backtracking / bitmasks", "DP", "Greedy", "Sliding window"], 0,
     "You must output 2^n subsets; backtracking (include/exclude) or iterating masks enumerates them."),
    (6, "concept", "In backtracking, why append path[:] instead of path to the results?",
     ["It is faster", "path keeps changing; you need a snapshot copy", "Lists can't be appended", "To sort it"], 1,
     "All stored references would point to the same list, which ends empty after backtracking."),
    (6, "pattern", "Place n queens so none attack each other.",
     ["Backtracking with column/diagonal sets", "Greedy", "BFS", "Sorting"], 0,
     "Place row by row; prune using sets for columns, r−c and r+c diagonals."),
    (6, "complexity", "Generating all permutations of n items costs at least:",
     ["O(n^2)", "O(2^n)", "O(n · n!)", "O(n log n)"], 2,
     "There are n! permutations, each of length n to output."),

    # ---------------- Phase 7: trees, heaps, tries ----------------
    (7, "pattern", "Return the values of a binary tree level by level.",
     ["DFS preorder", "BFS with a queue, processing len(queue) nodes per level", "Inorder traversal", "Heap"], 1,
     "BFS naturally visits nodes in level order."),
    (7, "pattern", "Find the k largest elements from a stream of 10^6 numbers with small memory.",
     ["Sort everything", "Min-heap of size k", "Max-heap of everything", "Binary search"], 1,
     "Keep the k largest seen; the heap top is the smallest of them — replace it when a bigger number arrives."),
    (7, "concept", "An inorder traversal of a valid BST yields:",
     ["Random order", "Sorted increasing order", "Level order", "Reverse order"], 1,
     "Left subtree < node < right subtree, visited left-node-right."),
    (7, "pattern", "Autocomplete: find all words starting with a prefix, many queries.",
     ["Trie", "Hash set", "Sorting each query", "Heap"], 0,
     "A trie walks the prefix in O(len(prefix)) and then enumerates its subtree."),
    (7, "pattern", "Maintain the running median of a stream.",
     ["Two heaps (max-heap low half, min-heap high half)", "Sorted list re-sorted each time", "Stack", "Trie"], 0,
     "Balanced halves give the median from the heap tops in O(1); inserts cost O(log n)."),

    # ---------------- Phase 8: graphs ----------------
    (8, "pattern", "Minimum number of moves in a grid where each move costs 1.",
     ["DFS", "BFS", "Dijkstra", "Union-Find"], 1,
     "Unweighted shortest path → BFS explores in order of distance."),
    (8, "pattern", "Courses with prerequisites: can all be finished?",
     ["Topological sort / cycle detection", "MST", "BFS shortest path", "Two pointers"], 0,
     "Impossible exactly when the prerequisite graph has a cycle."),
    (8, "pattern", "Edges arrive one by one; detect the first edge that creates a cycle (undirected).",
     ["Union-Find", "Dijkstra", "Topological sort", "Heap"], 0,
     "If both endpoints already share a root, the edge closes a cycle."),
    (8, "concept", "Why does Dijkstra fail with negative edge weights?",
     ["Heaps can't hold negatives", "A finalised node could later get a shorter path via a negative edge",
      "It loops forever", "It doesn't fail"], 1,
     "Dijkstra's greedy finalisation assumes paths only get longer as you add edges."),
    (8, "pattern", "Cheapest flight from A to B using at most k stops.",
     ["Plain Dijkstra", "Bellman-Ford limited to k+1 rounds (or BFS by levels)", "DFS without pruning", "MST"], 1,
     "The hop limit breaks Dijkstra's assumptions; relaxing edges k+1 times respects it."),

    # ---------------- Phase 9: greedy ----------------
    (9, "pattern", "Maximum number of non-overlapping meetings.",
     ["Sort by start time", "Sort by end time and pick greedily", "DP over all subsets", "Heap of durations"], 1,
     "Finishing earliest leaves the most room for the rest (exchange argument)."),
    (9, "concept", "Coins [1, 3, 4], amount 6. Greedy (largest coin first) gives:",
     ["2 coins — optimal", "3 coins — not optimal (3+3 is better)", "1 coin", "Impossible"], 1,
     "Greedy picks 4+1+1. Arbitrary coin systems need DP."),
    (9, "concept", "How do you justify a greedy algorithm?",
     ["It passes the examples", "Exchange argument: swapping in the greedy choice never makes things worse",
      "It is fast", "It uses sorting"], 1,
     "Without a proof idea, greedy is a guess."),

    # ---------------- Phase 10: dynamic programming ----------------
    (10, "pattern", "Number of ways to climb n stairs taking 1 or 2 steps.",
     ["Greedy", "1D DP: ways(n) = ways(n−1) + ways(n−2)", "Backtracking output all paths", "Binary search"], 1,
     "The last step is 1 or 2 — sum the ways to reach the two previous stairs."),
    (10, "pattern", "Minimum edits (insert/delete/replace) to convert word1 into word2.",
     ["Greedy", "2D DP over prefixes", "Sliding window", "Two pointers"], 1,
     "dp[i][j] depends on dp[i−1][j], dp[i][j−1], dp[i−1][j−1] — classic two-sequence DP."),
    (10, "pattern", "Can the array be split into two subsets with equal sum?",
     ["Sorting + two pointers", "0/1 knapsack (subset sum to total/2)", "Greedy", "Heap"], 1,
     "Each number is used once; ask whether total/2 is reachable."),
    (10, "concept", "In 1D 0/1 knapsack DP, why iterate the capacity downward?",
     ["It is faster", "So each item is used at most once (dp[c−w] still holds the previous item state)",
      "To handle negatives", "No reason"], 1,
     "Iterating upward would let an item be reused — that is the unbounded variant."),
    (10, "concept", "A problem is a good DP candidate when it has:",
     ["Sorted input", "Optimal substructure and overlapping subproblems", "A graph", "Unique values"], 1,
     "Overlapping subproblems make caching worthwhile; optimal substructure makes the recurrence valid."),

    # ---------------- Phase 11: intervals, bits ----------------
    (11, "pattern", "Minimum number of meeting rooms required.",
     ["Sort by start + min-heap of end times (or sweep line)", "Merge intervals", "Binary search", "Stack"], 0,
     "The heap size is the number of meetings running at once."),
    (11, "pattern", "Every number appears twice except one. Find it in O(1) space.",
     ["Sort", "XOR all numbers", "Hash set", "Sum formula"], 1,
     "a ^ a = 0 and a ^ 0 = a, so pairs cancel."),
    (11, "concept", "What does x & (x − 1) do?",
     ["Sets the lowest bit", "Clears the lowest set bit", "Doubles x", "Negates x"], 1,
     "Subtracting 1 flips the lowest set bit and the zeros below it; AND clears that bit."),
    (11, "pattern", "Merge all overlapping intervals.",
     ["Sort by start, extend the last merged interval", "Sort by length", "Heap", "Union-Find"], 0,
     "After sorting by start, an interval can only overlap the most recently merged one."),
]


def _build():
    out = []
    for i, (phase, area, q, options, ans, expl) in enumerate(_RAW, start=1):
        out.append({
            "id": f"Q{i:03d}",
            "phase": phase,
            "area": area,
            "question": q,
            "options": options,
            "answer_idx": ans,
            "explanation": expl,
        })
    return out


QUESTIONS = _build()
