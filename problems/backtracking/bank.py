"""Backtracking: choose → explore → un-choose over subsets, permutations, combinations, boards."""

PROBLEMS = [
    {
        "id": "BKT-001", "title": "All Subsets", "difficulty": "Medium",
        "pattern": "Backtracking", "also": ["Bit Manipulation"], "data_structure": "Array",
        "prerequisites": ["Recursion"], "minutes": 15,
        "outcome": "Learn the include/exclude decision tree and the start-index template.",
        "source": "Classic (LeetCode 78)",
        "description": "Given distinct integers `nums`, return all possible subsets (the power set). Any order.",
        "io": "Input: nums (list[int]). Output: list of subsets.",
        "constraints": "1 <= n <= 10",
        "hints": ["Each element is either in or out: 2^n subsets.",
                  "Template: record path, then for i from start: add nums[i], recurse with i+1, remove."],
        "function": "subsets", "compare": "unordered_nested",
        "signature": "def subsets(nums: list[int]) -> list[list[int]]:",
        "tests": [[[[1, 2, 3]], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]], [[[0]], [[], [0]]]],
        "approaches": [
            {"name": "Iterative doubling", "idea": "For each x, add x to every existing subset.", "time": "O(n·2^n)", "space": "O(n·2^n)",
             "code": """def subsets(nums):
    result = [[]]
    for x in nums:
        result += [s + [x] for s in result]
    return result"""},
            {"name": "Backtracking", "idea": "Every node of the recursion tree is a subset.", "time": "O(n·2^n)", "space": "O(n) recursion",
             "code": """def subsets(nums):
    out, path = [], []

    def backtrack(start):
        out.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return out"""},
            {"name": "Bitmasks", "idea": "Mask m selects nums[i] when bit i is set.", "time": "O(n·2^n)", "space": "O(1) extra"},
        ],
        "comparison": "All three enumerate 2^n subsets — the output size dominates. Backtracking generalises best to "
                      "constraints (duplicates, target sums, pruning).",
        "key_insight": "Copy the path when recording (path[:]), because it keeps changing.",
        "edge_cases": ["Empty subset must be included"],
    },
    {
        "id": "BKT-002", "title": "Subsets With Duplicates", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "Array",
        "prerequisites": ["BKT-001"], "minutes": 20,
        "outcome": "Skip duplicate choices at the same tree level after sorting.",
        "source": "Classic (LeetCode 90)",
        "description": "`nums` may contain duplicates. Return all unique subsets. Any order.",
        "io": "Input: nums (list[int]). Output: list of unique subsets.",
        "constraints": "1 <= n <= 10",
        "hints": ["Sort first.", "In the loop, skip nums[i] if i > start and nums[i] == nums[i-1]."],
        "function": "subsets_with_dup", "compare": "unordered_nested",
        "signature": "def subsets_with_dup(nums: list[int]) -> list[list[int]]:",
        "tests": [[[[1, 2, 2]], [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]], [[[0]], [[], [0]]]],
        "approaches": [
            {"name": "Generate all + set", "idea": "Deduplicate with tuples.", "time": "O(n·2^n)", "space": "O(n·2^n)"},
            {"name": "Backtracking with level skipping", "idea": "Same value can't start two branches at one level.", "time": "O(n·2^n)", "space": "O(n)",
             "code": """def subsets_with_dup(nums):
    nums.sort()
    out, path = [], []

    def backtrack(start):
        out.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return out"""},
        ],
        "key_insight": "Duplicates are skipped per level (i > start), not globally.",
        "edge_cases": ["All duplicates"],
    },
    {
        "id": "BKT-003", "title": "All Permutations", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "Array",
        "prerequisites": ["BKT-001"], "minutes": 15,
        "outcome": "Track used elements to build orderings.",
        "source": "Classic (LeetCode 46)",
        "description": "Return all permutations of distinct integers `nums`. Any order.",
        "io": "Input: nums (list[int]). Output: list of permutations.",
        "constraints": "1 <= n <= 6",
        "hints": ["At each position choose any unused element."],
        "function": "permute", "compare": "unordered",
        "signature": "def permute(nums: list[int]) -> list[list[int]]:",
        "tests": [[[[1, 2, 3]], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]], [[[0, 1]], [[0, 1], [1, 0]]], [[[1]], [[1]]]],
        "approaches": [
            {"name": "Backtracking with used flags", "idea": "Choose unused, recurse, unchoose.", "time": "O(n·n!)", "space": "O(n)",
             "code": """def permute(nums):
    out, path = [], []
    used = [False] * len(nums)

    def backtrack():
        if len(path) == len(nums):
            out.append(path[:])
            return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True
                path.append(x)
                backtrack()
                path.pop()
                used[i] = False

    backtrack()
    return out"""},
            {"name": "itertools.permutations", "idea": "Library — know it, but be able to write it.", "time": "O(n·n!)", "space": "O(n·n!)"},
        ],
        "key_insight": "Subsets use a start index; permutations use a used[] set.",
        "edge_cases": ["Single element"],
    },
    {
        "id": "BKT-004", "title": "Permutations With Duplicates", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "Array",
        "prerequisites": ["BKT-003", "BKT-002"], "minutes": 25,
        "outcome": "Combine used[] with sorted duplicate skipping.",
        "source": "Classic (LeetCode 47)",
        "description": "`nums` may contain duplicates. Return all unique permutations. Any order.",
        "io": "Input: nums (list[int]). Output: list of unique permutations.",
        "constraints": "1 <= n <= 8",
        "hints": ["Sort. Skip nums[i] if it equals nums[i-1] and nums[i-1] is NOT used (same level duplicate)."],
        "function": "permute_unique", "compare": "unordered",
        "signature": "def permute_unique(nums: list[int]) -> list[list[int]]:",
        "tests": [[[[1, 1, 2]], [[1, 1, 2], [1, 2, 1], [2, 1, 1]]], [[[1, 2, 3]], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]]],
        "approaches": [
            {"name": "Count-based backtracking", "idea": "Choose from a Counter of remaining values.", "time": "O(n·n!)", "space": "O(n)",
             "code": """from collections import Counter

def permute_unique(nums):
    counts = Counter(nums)
    out, path = [], []

    def backtrack():
        if len(path) == len(nums):
            out.append(path[:])
            return
        for x in counts:
            if counts[x] > 0:
                counts[x] -= 1
                path.append(x)
                backtrack()
                path.pop()
                counts[x] += 1

    backtrack()
    return out"""},
        ],
        "comparison": "Choosing from distinct values (a Counter) makes duplicates impossible by construction — often "
                      "cleaner than index-based skipping rules.",
        "key_insight": "Iterate over distinct choices, not over positions.",
        "edge_cases": ["All equal values"],
    },
    {
        "id": "BKT-005", "title": "Combination Sum (Reuse Allowed)", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "Array",
        "prerequisites": ["BKT-001"], "minutes": 20,
        "outcome": "Allow reuse by recursing with the same index; prune when the sum overshoots.",
        "source": "Classic (LeetCode 39)",
        "description": "Given distinct positive `candidates` and `target`, return all unique combinations summing to "
                       "target. A number may be used unlimited times. Any order.",
        "io": "Input: candidates (list[int]), target (int). Output: list of combinations.",
        "constraints": "1 <= n <= 30; 1 <= target <= 40",
        "hints": ["Recurse with i (not i+1) to allow reuse.", "Sort and break when a candidate exceeds the remaining sum."],
        "function": "combination_sum", "compare": "unordered_nested",
        "signature": "def combination_sum(candidates: list[int], target: int) -> list[list[int]]:",
        "tests": [[[[2, 3, 6, 7], 7], [[2, 2, 3], [7]]], [[[2, 3, 5], 8], [[2, 2, 2, 2], [2, 3, 3], [3, 5]]], [[[2], 1], []]],
        "approaches": [
            {"name": "Backtracking with pruning", "idea": "Sorted candidates allow early break.", "time": "Exponential (bounded by target/min)", "space": "O(target/min)",
             "code": """def combination_sum(candidates, target):
    candidates.sort()
    out, path = [], []

    def backtrack(start, remaining):
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:
                break
            path.append(c)
            backtrack(i, remaining - c)
            path.pop()

    backtrack(0, target)
    return out"""},
        ],
        "key_insight": "Start index controls reuse: i = reuse allowed, i + 1 = each element once.",
        "edge_cases": ["No combination"],
    },
    {
        "id": "BKT-006", "title": "Combination Sum (Each Once, Duplicates in Input)", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "Array",
        "prerequisites": ["BKT-005", "BKT-002"], "minutes": 25,
        "outcome": "Combine 'use once' with 'skip same-level duplicates'.",
        "source": "Classic (LeetCode 40)",
        "description": "`candidates` may contain duplicates; each number may be used at most once. Return all unique "
                       "combinations that sum to `target`. Any order.",
        "io": "Input: candidates (list[int]), target (int). Output: list of combinations.",
        "constraints": "1 <= n <= 100; 1 <= target <= 30",
        "hints": ["Recurse with i + 1; skip i > start with candidates[i] == candidates[i-1]."],
        "function": "combination_sum2", "compare": "unordered_nested",
        "signature": "def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:",
        "tests": [[[[10, 1, 2, 7, 6, 1, 5], 8], [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]], [[[2, 5, 2, 1, 2], 5], [[1, 2, 2], [5]]]],
        "approaches": [
            {"name": "Backtracking", "idea": "Sorted, i + 1, level de-duplication.", "time": "O(2^n) worst", "space": "O(n)",
             "code": """def combination_sum2(candidates, target):
    candidates.sort()
    out, path = [], []

    def backtrack(start, remaining):
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i + 1, remaining - candidates[i])
            path.pop()

    backtrack(0, target)
    return out"""},
        ],
        "key_insight": "Two independent knobs: reuse (start index) and dedupe (level skip).",
        "edge_cases": ["Many duplicates"],
    },
    {
        "id": "BKT-007", "title": "Combinations of K From N", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "Array",
        "prerequisites": ["BKT-001"], "minutes": 15,
        "outcome": "Prune branches that cannot reach size k.",
        "source": "Classic (LeetCode 77)",
        "description": "Return all combinations of k numbers chosen from 1..n. Any order.",
        "io": "Input: n, k (int). Output: list of combinations.",
        "constraints": "1 <= k <= n <= 20",
        "hints": ["If the numbers left are fewer than the slots left, stop."],
        "function": "combine", "compare": "unordered_nested",
        "signature": "def combine(n: int, k: int) -> list[list[int]]:",
        "tests": [[[4, 2], [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]], [[1, 1], [[1]]]],
        "approaches": [
            {"name": "Backtracking with pruning", "idea": "Upper bound of loop leaves room for remaining picks.", "time": "O(k·C(n,k))", "space": "O(k)",
             "code": """def combine(n, k):
    out, path = [], []

    def backtrack(start):
        if len(path) == k:
            out.append(path[:])
            return
        for x in range(start, n - (k - len(path)) + 2):
            path.append(x)
            backtrack(x + 1)
            path.pop()

    backtrack(1)
    return out"""},
        ],
        "key_insight": "Prune impossible branches before entering them.",
        "edge_cases": ["k = n"],
    },
    {
        "id": "BKT-008", "title": "Phone Keypad Letter Combinations", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "String",
        "prerequisites": ["BKT-001"], "minutes": 15,
        "outcome": "Backtrack over positions where each position has its own choice set.",
        "source": "Classic (LeetCode 17)",
        "description": "Given a string of digits 2-9, return all letter combinations they could represent on a phone "
                       "keypad (2: abc, 3: def, ..., 9: wxyz), in lexicographic order. Return [] for empty input.",
        "io": "Input: digits (str). Output: list[str].",
        "constraints": "0 <= len(digits) <= 4",
        "hints": ["Depth = digit index; branching = letters for that digit."],
        "function": "letter_combinations",
        "signature": "def letter_combinations(digits: str) -> list[str]:",
        "tests": [[["23"], ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]], [[""], []], [["2"], ["a", "b", "c"]]],
        "approaches": [
            {"name": "Backtracking", "idea": "One level per digit.", "time": "O(4^n · n)", "space": "O(n)",
             "code": """def letter_combinations(digits):
    if not digits:
        return []
    keys = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
    out = []

    def backtrack(i, path):
        if i == len(digits):
            out.append(path)
            return
        for ch in keys[digits[i]]:
            backtrack(i + 1, path + ch)

    backtrack(0, '')
    return out"""},
        ],
        "key_insight": "Cartesian product = backtracking over positions.",
        "edge_cases": ["Empty input", "Digits 7/9 have 4 letters"],
    },
    {
        "id": "BKT-009", "title": "Generate Balanced Parentheses", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "String",
        "prerequisites": ["STK-001"], "minutes": 20,
        "outcome": "Use validity constraints (open < n, close < open) to prune generation.",
        "source": "Classic (LeetCode 22)",
        "description": "Return all well-formed combinations of `n` pairs of parentheses, in lexicographic order.",
        "io": "Input: n (int). Output: list[str].",
        "constraints": "1 <= n <= 8",
        "hints": ["You may add '(' if opens < n, and ')' if closes < opens."],
        "function": "generate_parenthesis",
        "signature": "def generate_parenthesis(n: int) -> list[str]:",
        "tests": [[[3], ["((()))", "(()())", "(())()", "()(())", "()()()"]], [[1], ["()"]]],
        "approaches": [
            {"name": "Generate all + filter", "idea": "2^(2n) strings, keep valid ones.", "time": "O(2^(2n)·n)", "space": "O(n)"},
            {"name": "Constrained backtracking", "idea": "Never create an invalid prefix.", "time": "O(Catalan(n)·n)", "space": "O(n)",
             "code": """def generate_parenthesis(n):
    out = []

    def backtrack(path, opens, closes):
        if len(path) == 2 * n:
            out.append(path)
            return
        if opens < n:
            backtrack(path + '(', opens + 1, closes)
        if closes < opens:
            backtrack(path + ')', opens, closes + 1)

    backtrack('', 0, 0)
    return out"""},
        ],
        "key_insight": "Encode validity as state so only valid prefixes are explored.",
        "edge_cases": ["n = 1"],
    },
    {
        "id": "BKT-010", "title": "Palindrome Partitioning", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "String",
        "prerequisites": ["BKT-001", "STR-002"], "minutes": 25,
        "outcome": "Backtrack over cut positions with a validity check per piece.",
        "source": "Classic (LeetCode 131)",
        "description": "Partition `s` so every substring is a palindrome. Return all such partitions. Any order.",
        "io": "Input: s (str). Output: list of partitions (list[str]).",
        "constraints": "1 <= len(s) <= 16",
        "hints": ["Choose the first piece s[start:end] if it's a palindrome, then partition the rest."],
        "function": "partition", "compare": "unordered",
        "signature": "def partition(s: str) -> list[list[str]]:",
        "tests": [[["aab"], [["a", "a", "b"], ["aa", "b"]]], [["a"], [["a"]]], [["aba"], [["a", "b", "a"], ["aba"]]]],
        "approaches": [
            {"name": "Backtracking on cut points", "idea": "Try each palindromic prefix.", "time": "O(n·2^n)", "space": "O(n)",
             "code": """def partition(s):
    out, path = [], []

    def backtrack(start):
        if start == len(s):
            out.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece == piece[::-1]:
                path.append(piece)
                backtrack(end)
                path.pop()

    backtrack(0)
    return out"""},
        ],
        "comparison": "Pre-computing an is_palindrome[i][j] DP table removes repeated palindrome checks.",
        "key_insight": "Partition problems branch on where the next cut goes.",
        "edge_cases": ["Single character"],
    },
    {
        "id": "BKT-011", "title": "Word Search in Grid", "difficulty": "Medium",
        "pattern": "Backtracking", "also": ["Graph DFS", "Matrix Traversal"], "data_structure": "2D Array",
        "prerequisites": ["BKT-001", "Matrix Traversal"], "minutes": 25,
        "outcome": "Grid DFS with in-place visited marking and restoration.",
        "source": "Classic (LeetCode 79)",
        "description": "Return True if `word` can be formed from sequentially adjacent (up/down/left/right) cells of "
                       "`board`, using each cell at most once.",
        "io": "Input: board (list[list[str]]), word (str). Output: bool.",
        "constraints": "1 <= m, n <= 6; 1 <= len(word) <= 15",
        "hints": ["Start DFS from each cell matching word[0].", "Mark a cell as used (e.g. '#') and restore it when backtracking."],
        "function": "exist",
        "signature": "def exist(board: list[list[str]], word: str) -> bool:",
        "tests": [[[[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"], True],
                  [[[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE"], True],
                  [[[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"], False]],
        "approaches": [
            {"name": "DFS backtracking", "idea": "Explore 4 directions; undo marks.", "time": "O(m·n·3^L)", "space": "O(L)",
             "code": """def exist(board, word):
    m, n = len(board), len(board[0])

    def dfs(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < m and 0 <= c < n) or board[r][c] != word[i]:
            return False
        saved, board[r][c] = board[r][c], '#'
        found = any(dfs(r + dr, c + dc, i + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        board[r][c] = saved
        return found

    return any(dfs(r, c, 0) for r in range(m) for c in range(n))"""},
        ],
        "key_insight": "Backtracking must undo every state change on the way out.",
        "edge_cases": ["Reusing a cell", "Single cell board"],
    },
    {
        "id": "BKT-012", "title": "N-Queens Count", "difficulty": "Hard",
        "pattern": "Backtracking", "data_structure": "HashSet",
        "prerequisites": ["BKT-003"], "minutes": 30,
        "outcome": "Place one queen per row and track attacked columns and diagonals in sets.",
        "source": "Classic (LeetCode 52 - N-Queens II)",
        "description": "Return the number of ways to place `n` queens on an n×n board so no two attack each other.",
        "io": "Input: n (int). Output: int.",
        "constraints": "1 <= n <= 9",
        "hints": ["One queen per row → recurse on rows.", "Diagonals: r - c is constant on one, r + c on the other."],
        "function": "total_n_queens",
        "signature": "def total_n_queens(n: int) -> int:",
        "tests": [[[4], 2], [[1], 1], [[8], 92], [[3], 0]],
        "approaches": [
            {"name": "Row-by-row backtracking with sets", "idea": "O(1) conflict checks.", "time": "O(n!)", "space": "O(n)",
             "code": """def total_n_queens(n):
    cols, diag, anti = set(), set(), set()

    def place(r):
        if r == n:
            return 1
        count = 0
        for c in range(n):
            if c in cols or r - c in diag or r + c in anti:
                continue
            cols.add(c); diag.add(r - c); anti.add(r + c)
            count += place(r + 1)
            cols.remove(c); diag.remove(r - c); anti.remove(r + c)
        return count

    return place(0)"""},
        ],
        "key_insight": "Pick a decision order that enforces one constraint for free (one queen per row).",
        "edge_cases": ["n = 2, 3 have no solutions"],
    },
    {
        "id": "BKT-013", "title": "Sudoku Solver", "difficulty": "Hard",
        "pattern": "Backtracking", "also": ["Hashing"], "data_structure": "HashSet",
        "prerequisites": ["BKT-012", "HSH-006"], "minutes": 45,
        "outcome": "Constraint-satisfaction search with fast validity checks.",
        "source": "Classic (LeetCode 37)",
        "description": "Fill the empty cells ('.') of a 9×9 Sudoku so every row, column and 3×3 box contains 1-9 "
                       "exactly once. Modify the board in place (a unique solution exists).",
        "io": "Input: board modified in place. Output: None.",
        "constraints": "Unique solution",
        "hints": ["Keep sets for rows, columns and boxes.", "Try digits in each empty cell; backtrack on dead ends."],
        "function": "solve_sudoku", "inplace": True,
        "signature": "def solve_sudoku(board: list[list[str]]) -> None:",
        "tests": [[[[["5", "3", ".", ".", "7", ".", ".", ".", "."], ["6", ".", ".", "1", "9", "5", ".", ".", "."], [".", "9", "8", ".", ".", ".", ".", "6", "."],
                     ["8", ".", ".", ".", "6", ".", ".", ".", "3"], ["4", ".", ".", "8", ".", "3", ".", ".", "1"], ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                     [".", "6", ".", ".", ".", ".", "2", "8", "."], [".", ".", ".", "4", "1", "9", ".", ".", "5"], [".", ".", ".", ".", "8", ".", ".", "7", "9"]]],
                   [["5", "3", "4", "6", "7", "8", "9", "1", "2"], ["6", "7", "2", "1", "9", "5", "3", "4", "8"], ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
                    ["8", "5", "9", "7", "6", "1", "4", "2", "3"], ["4", "2", "6", "8", "5", "3", "7", "9", "1"], ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
                    ["9", "6", "1", "5", "3", "7", "2", "8", "4"], ["2", "8", "7", "4", "1", "9", "6", "3", "5"], ["3", "4", "5", "2", "8", "6", "1", "7", "9"]]]],
        "approaches": [
            {"name": "Backtracking with constraint sets", "idea": "Fill empties in order; undo on failure.", "time": "Exponential worst case, fast in practice", "space": "O(81)",
             "code": """def solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empties = []
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d == '.':
                empties.append((r, c))
            else:
                rows[r].add(d); cols[c].add(d); boxes[r // 3 * 3 + c // 3].add(d)

    def solve(i):
        if i == len(empties):
            return True
        r, c = empties[i]
        b = r // 3 * 3 + c // 3
        for d in '123456789':
            if d in rows[r] or d in cols[c] or d in boxes[b]:
                continue
            board[r][c] = d
            rows[r].add(d); cols[c].add(d); boxes[b].add(d)
            if solve(i + 1):
                return True
            rows[r].remove(d); cols[c].remove(d); boxes[b].remove(d)
        board[r][c] = '.'
        return False

    solve(0)"""},
        ],
        "comparison": "Choosing the cell with the fewest candidates first (MRV heuristic) speeds things up a lot.",
        "key_insight": "Backtracking = DFS over partial assignments, pruned by constraints.",
        "edge_cases": ["Already solved board"],
    },
    {
        "id": "BKT-014", "title": "Restore IP Addresses", "difficulty": "Medium",
        "pattern": "Backtracking", "data_structure": "String",
        "prerequisites": ["BKT-010"], "minutes": 25,
        "outcome": "Partition with fixed number of parts and per-part validation.",
        "source": "Classic (LeetCode 93)",
        "description": "Return all valid IPv4 addresses formed by inserting three dots into the digit string `s`. Each "
                       "part is 0-255 with no leading zeros (except '0'). Any order.",
        "io": "Input: s (str). Output: list[str].",
        "constraints": "1 <= len(s) <= 20",
        "hints": ["Each part has 1-3 digits; you need exactly 4 parts.",
                  "Prune if remaining digits are too few or too many for the remaining parts."],
        "function": "restore_ip_addresses", "compare": "unordered",
        "signature": "def restore_ip_addresses(s: str) -> list[str]:",
        "tests": [[["25525511135"], ["255.255.11.135", "255.255.111.35"]], [["0000"], ["0.0.0.0"]], [["101023"], ["1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"]]],
        "approaches": [
            {"name": "Backtracking over parts", "idea": "Choose part length 1-3 with validation.", "time": "O(3^4)", "space": "O(1)",
             "code": """def restore_ip_addresses(s):
    out, parts = [], []

    def backtrack(start):
        remaining = len(s) - start
        need = 4 - len(parts)
        if remaining < need or remaining > 3 * need:
            return
        if need == 0:
            out.append('.'.join(parts))
            return
        for length in range(1, 4):
            piece = s[start:start + length]
            if len(piece) < length:
                break
            if (piece[0] == '0' and length > 1) or int(piece) > 255:
                continue
            parts.append(piece)
            backtrack(start + length)
            parts.pop()

    backtrack(0)
    return out"""},
        ],
        "key_insight": "Counting-based pruning (remaining length vs remaining parts) kills most branches early.",
        "edge_cases": ["Leading zeros", "Too short/long strings"],
    },
]
