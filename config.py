"""Central configuration for DSA Mastery.

Everything that defines *how the platform teaches* lives here: the learning
phases, the pattern vocabulary, revision intervals, mistake categories and the
45-minute daily structure. Change values here rather than inside modules.
"""
from __future__ import annotations

import os
from pathlib import Path

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = Path(os.environ.get("DSA_DB_PATH", DATA_DIR / "dsa_mastery.db"))
BACKUP_DIR = DATA_DIR / "backups"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"
LEARNING_DIR = BASE_DIR / "learning_material"
PROBLEMS_DIR = BASE_DIR / "problems"
PRACTICE_DIR = BASE_DIR / "practice"
SOLUTIONS_DIR = PRACTICE_DIR / "solutions"
ATTEMPTS_DIR = PRACTICE_DIR / "attempts"
CUSTOM_PROBLEMS_DIR = PRACTICE_DIR / "custom_problems"
NOTES_DIR = BASE_DIR / "notes"
DAILY_LOG_DIR = NOTES_DIR / "daily_logs"
MISTAKE_NOTES_DIR = NOTES_DIR / "mistakes"
PATTERN_NOTES_DIR = NOTES_DIR / "important_patterns"
REVISION_DIR = BASE_DIR / "revision"

# --------------------------------------------------------------------------- #
# Daily 45-minute structure
# --------------------------------------------------------------------------- #
DAILY_MINUTES = 45
DAILY_BLOCKS = [
    {"key": "recall", "title": "Recall & Revise", "minutes": 5,
     "goal": "Re-activate yesterday's concept and recall the approach of one due problem from memory."},
    {"key": "learn", "title": "Learn One Concept", "minutes": 10,
     "goal": "Study ONE pattern page deeply. Focus on *why* it works and its recognition clues."},
    {"key": "solve", "title": "Solve Independently", "minutes": 25,
     "goal": "Solve 1-2 problems with no hints for the first 15 minutes. Follow the 12-step workflow."},
    {"key": "reflect", "title": "Reflect & Record", "minutes": 5,
     "goal": "Log mistakes and write a 3-line summary of what you learned."},
]
SOLVE_BLOCK_MINUTES = 25
HINT_LOCK_MINUTES = 15  # suggested struggle time before hints

# --------------------------------------------------------------------------- #
# Attempt statuses (Section 10)
# --------------------------------------------------------------------------- #
STATUSES = {
    "independent": "Solved independently",
    "hints": "Solved with hints",
    "solution": "Solved after viewing solution",
    "unable": "Unable to solve",
    "needs_revision": "Needs revision",
}
SOLVED_STATUSES = ("independent", "hints", "solution")

# --------------------------------------------------------------------------- #
# Spaced repetition (Section 9)
# --------------------------------------------------------------------------- #
# Stage i means "the next gap is REVISION_INTERVALS[i] days".
REVISION_INTERVALS = [1, 3, 7, 14, 30]
MAINTENANCE_INTERVAL = 90  # mastered problems get a light check every 90 days

# --------------------------------------------------------------------------- #
# Mistake categories (Section 11)
# --------------------------------------------------------------------------- #
MISTAKE_CATEGORIES = [
    "Problem misunderstanding",
    "Incorrect pattern selection",
    "Logical error",
    "Implementation error",
    "Edge case failure",
    "Time complexity issue",
    "Space complexity issue",
    "Python syntax/API issue",
    "Could not derive optimized approach",
]

DIFFICULTIES = ["Easy", "Medium", "Hard"]

# --------------------------------------------------------------------------- #
# Pattern vocabulary. Every problem's `pattern` must be one of these.
# Family groups related patterns so a "close" guess earns partial credit.
# --------------------------------------------------------------------------- #
PATTERN_FAMILY = {
    "Brute Force / Simulation": "Simulation",
    "Hashing": "Hashing",
    "Frequency Counting": "Hashing",
    "Prefix Sum": "Prefix Sum",
    "Kadane": "Kadane",
    "Difference Array": "Prefix Sum",
    "Matrix Traversal": "Simulation",
    "Two Pointers": "Two Pointers",
    "Sliding Window": "Sliding Window",
    "Binary Search": "Binary Search",
    "Binary Search on Answer": "Binary Search",
    "Sorting": "Sorting",
    "Stack": "Stack",
    "Monotonic Stack": "Stack",
    "Queue / Deque": "Queue",
    "Monotonic Queue": "Queue",
    "Linked List Manipulation": "Linked List",
    "Fast & Slow Pointers": "Linked List",
    "Recursion": "Recursion",
    "Divide and Conquer": "Recursion",
    "Backtracking": "Backtracking",
    "Tree DFS": "Tree",
    "Tree BFS": "Tree",
    "BST": "Tree",
    "Heap / Top-K": "Heap",
    "Two Heaps": "Heap",
    "K-way Merge": "Heap",
    "Graph BFS": "Graph",
    "Graph DFS": "Graph",
    "Topological Sort": "Graph",
    "Union Find": "Graph",
    "Shortest Path": "Graph",
    "Minimum Spanning Tree": "Graph",
    "Greedy": "Greedy",
    "Intervals": "Intervals",
    "1D DP": "DP",
    "2D DP": "DP",
    "Knapsack DP": "DP",
    "Interval DP": "DP",
    "State Machine DP": "DP",
    "Tree DP": "DP",
    "Graph DP / Memoized DFS": "DP",
    "Bit Manipulation": "Bit Manipulation",
    "Trie": "Trie",
    "Design": "Design",
}
PATTERNS = list(PATTERN_FAMILY)

# Which learning page teaches each pattern (used for weak-pattern study plans).
PATTERN_TOPIC = {
    "Brute Force / Simulation": "brute_force",
    "Hashing": "hashing_frequency",
    "Frequency Counting": "hashing_frequency",
    "Prefix Sum": "prefix_suffix_sum",
    "Kadane": "kadane",
    "Difference Array": "difference_array",
    "Matrix Traversal": "matrix_traversal",
    "Two Pointers": "two_pointers",
    "Sliding Window": "sliding_window",
    "Binary Search": "binary_search",
    "Binary Search on Answer": "binary_search_on_answer",
    "Sorting": "sorting_based",
    "Stack": "stack_queue_deque",
    "Monotonic Stack": "monotonic_stack",
    "Queue / Deque": "stack_queue_deque",
    "Monotonic Queue": "monotonic_queue",
    "Linked List Manipulation": "linked_list",
    "Fast & Slow Pointers": "fast_slow_pointers",
    "Recursion": "recursion",
    "Divide and Conquer": "divide_and_conquer",
    "Backtracking": "backtracking",
    "Tree DFS": "trees_bst",
    "Tree BFS": "trees_bst",
    "BST": "trees_bst",
    "Heap / Top-K": "heaps",
    "Two Heaps": "heaps",
    "K-way Merge": "heaps",
    "Graph BFS": "graphs_bfs_dfs",
    "Graph DFS": "graphs_bfs_dfs",
    "Topological Sort": "topological_sort",
    "Union Find": "union_find",
    "Shortest Path": "shortest_paths",
    "Minimum Spanning Tree": "minimum_spanning_tree",
    "Greedy": "greedy",
    "Intervals": "intervals",
    "1D DP": "dp_1d",
    "2D DP": "dp_2d",
    "Knapsack DP": "knapsack",
    "Interval DP": "dp_2d",
    "State Machine DP": "dp_1d",
    "Tree DP": "tree_dp",
    "Graph DP / Memoized DFS": "graph_dp",
    "Bit Manipulation": "bit_manipulation",
    "Trie": "tries",
    "Design": "stack_queue_deque",
}

# --------------------------------------------------------------------------- #
# Problem categories (folders inside problems/)
# --------------------------------------------------------------------------- #
CATEGORIES = {
    "arrays": {"title": "Arrays", "prefix": "ARR", "phase": 2},
    "strings": {"title": "Strings", "prefix": "STR", "phase": 2},
    "hashing": {"title": "Hashing", "prefix": "HSH", "phase": 2},
    "two_pointers": {"title": "Two Pointers", "prefix": "TWP", "phase": 3},
    "sliding_window": {"title": "Sliding Window", "prefix": "SLW", "phase": 3},
    "binary_search": {"title": "Binary Search", "prefix": "BSR", "phase": 4},
    "sorting": {"title": "Sorting", "prefix": "SRT", "phase": 4},
    "stacks": {"title": "Stacks", "prefix": "STK", "phase": 5},
    "queues": {"title": "Queues & Deques", "prefix": "QUE", "phase": 5},
    "linked_lists": {"title": "Linked Lists", "prefix": "LNK", "phase": 5},
    "recursion": {"title": "Recursion", "prefix": "REC", "phase": 6},
    "backtracking": {"title": "Backtracking", "prefix": "BKT", "phase": 6},
    "trees": {"title": "Trees", "prefix": "TRE", "phase": 7},
    "heaps": {"title": "Heaps", "prefix": "HEP", "phase": 7},
    "tries": {"title": "Tries", "prefix": "TRI", "phase": 7},
    "graphs": {"title": "Graphs", "prefix": "GRA", "phase": 8},
    "greedy": {"title": "Greedy", "prefix": "GRD", "phase": 9},
    "dynamic_programming": {"title": "Dynamic Programming", "prefix": "DPR", "phase": 10},
    "intervals": {"title": "Intervals", "prefix": "INT", "phase": 11},
    "bit_manipulation": {"title": "Bit Manipulation", "prefix": "BIT", "phase": 11},
}

# --------------------------------------------------------------------------- #
# Learning path (Section 13). Topics are learning-page slugs (see
# learning_material/curriculum.py). Progress is understanding-based: a phase is
# "complete" when the criteria in PHASE_COMPLETION are met — never by date.
# --------------------------------------------------------------------------- #
PHASES = [
    {"id": 1, "title": "Foundations & Problem-Solving",
     "why": "Every later phase depends on reading constraints, estimating complexity and having a repeatable method.",
     "topics": ["problem_solving_method", "pattern_recognition", "big_o", "constraints_analysis",
                "recursion_complexity", "amortized_analysis"]},
    {"id": 2, "title": "Arrays, Strings & Hashing",
     "why": "Arrays and hash maps are the raw material of 60% of interview problems.",
     "topics": ["brute_force", "hashing_frequency", "prefix_suffix_sum", "kadane",
                "difference_array", "matrix_traversal"]},
    {"id": 3, "title": "Two Pointers & Sliding Window",
     "why": "The first big family of O(n²) → O(n) optimizations on linear data.",
     "topics": ["two_pointers", "sliding_window"]},
    {"id": 4, "title": "Binary Search & Sorting",
     "why": "Sorting creates structure; binary search exploits it — including searching over answers.",
     "topics": ["sorting_algorithms", "sorting_based", "binary_search", "binary_search_on_answer"]},
    {"id": 5, "title": "Stack, Queue & Linked List",
     "why": "Order-preserving structures; monotonic stacks/queues unlock 'next greater' and window-max problems.",
     "topics": ["stack_queue_deque", "monotonic_stack", "monotonic_queue", "linked_list",
                "fast_slow_pointers"]},
    {"id": 6, "title": "Recursion & Backtracking",
     "why": "Recursion is the gateway to trees, graphs and DP. Backtracking is systematic search.",
     "topics": ["recursion", "divide_and_conquer", "backtracking"]},
    {"id": 7, "title": "Trees, Heaps & Tries",
     "why": "Hierarchical data and priority-based selection.",
     "topics": ["trees_bst", "heaps", "tries"]},
    {"id": 8, "title": "Graphs",
     "why": "Graphs generalise trees; BFS/DFS/topo/Dijkstra/DSU solve connectivity and path problems.",
     "topics": ["graphs_bfs_dfs", "topological_sort", "union_find", "shortest_paths",
                "minimum_spanning_tree"]},
    {"id": 9, "title": "Greedy",
     "why": "Local choices that are provably globally optimal — learn to prove before you trust.",
     "topics": ["greedy"]},
    {"id": 10, "title": "Dynamic Programming",
     "why": "Optimal substructure + overlapping subproblems. The hardest and most rewarding phase.",
     "topics": ["dp_1d", "dp_2d", "knapsack", "tree_dp", "graph_dp"]},
    {"id": 11, "title": "Advanced Patterns",
     "why": "Intervals, bit tricks and mixed-pattern mastery.",
     "topics": ["intervals", "bit_manipulation"]},
]

PHASE_COMPLETION = {
    "min_topics_understood_pct": 100,  # every topic page marked "understood"
    "min_attempted_pct": 50,           # attempted at least half the phase's problems
    "min_independent_pct": 60,         # >= 60% of attempts solved independently
    "min_quiz_pct": 70,                # phase checkpoint quiz score
}

# Problems from SolvedQuestions.md that map onto the bank. Importing them puts
# them straight into the revision queue (spread over a few days).
PRIOR_SOLVED_IDS = [
    "HSH-001", "HSH-002", "HSH-012", "HSH-007", "ARR-014", "BIT-004", "STR-001",
    "SLW-002", "TWP-001", "TWP-004", "ARR-006", "TWP-005", "TWP-006", "ARR-007",
    "SLW-001", "SLW-003", "SLW-010", "ARR-005", "ARR-008", "ARR-003", "ARR-002",
    "ARR-004", "TWP-008", "SRT-001",
]
