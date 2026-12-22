"""Recursion: base cases, trusting the recursive call, divide and conquer, memoisation preview."""

PROBLEMS = [
    {
        "id": "REC-001", "title": "Fibonacci Number", "difficulty": "Easy",
        "pattern": "Recursion", "also": ["1D DP"], "data_structure": "None",
        "prerequisites": ["Functions"], "minutes": 10,
        "outcome": "See why naive recursion is exponential and how memoisation fixes it.",
        "source": "Classic (LeetCode 509)",
        "description": "F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2). Return F(n).",
        "io": "Input: n (int). Output: int.",
        "constraints": "0 <= n <= 90",
        "hints": ["Draw the recursion tree for n = 5. How many times is F(2) computed?",
                  "Cache results (memoisation) or build bottom-up with two variables."],
        "function": "fib",
        "signature": "def fib(n: int) -> int:",
        "tests": [[[2], 1], [[3], 2], [[4], 3], [[0], 0], [[50], 12586269025]],
        "approaches": [
            {"name": "Naive recursion", "idea": "Direct translation of the definition.", "time": "O(2^n)", "space": "O(n)"},
            {"name": "Memoised recursion", "idea": "functools.cache stores each F(k) once.", "time": "O(n)", "space": "O(n)",
             "code": """from functools import cache

@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)"""},
            {"name": "Iterative two variables", "idea": "Only the last two values matter.", "time": "O(n)", "space": "O(1)",
             "code": """def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a"""},
        ],
        "comparison": "The naive tree has ~2^n nodes but only n distinct subproblems — overlapping subproblems are the "
                      "signal for dynamic programming.",
        "key_insight": "Repeated subproblems in a recursion tree → memoise.",
        "edge_cases": ["n = 0, 1"],
    },
    {
        "id": "REC-002", "title": "Fast Power", "difficulty": "Medium",
        "pattern": "Divide and Conquer", "also": ["Recursion"], "data_structure": "None",
        "prerequisites": ["Recursion"], "minutes": 20,
        "outcome": "Halve the problem each call: x^n = (x^(n/2))².",
        "source": "Classic (LeetCode 50 - Pow(x, n))",
        "description": "Compute x raised to the integer power n (n may be negative) without using ** or pow().",
        "io": "Input: x (float), n (int). Output: float.",
        "constraints": "-100 < x < 100; -2^31 <= n <= 2^31 - 1",
        "hints": ["x^n = (x^(n//2))^2, times x if n is odd.", "For negative n compute 1 / x^(-n)."],
        "function": "my_pow", "compare": "float",
        "signature": "def my_pow(x: float, n: int) -> float:",
        "tests": [[[2.0, 10], 1024.0], [[2.1, 3], 9.261], [[2.0, -2], 0.25], [[1.0, 2147483647], 1.0], [[5.0, 0], 1.0]],
        "approaches": [
            {"name": "Multiply n times", "idea": "Linear loop.", "time": "O(n)", "space": "O(1)"},
            {"name": "Recursive halving", "idea": "Compute half once and square it.", "time": "O(log n)", "space": "O(log n)",
             "code": """def my_pow(x, n):
    if n < 0:
        return 1 / my_pow(x, -n)
    if n == 0:
        return 1.0
    half = my_pow(x, n // 2)
    return half * half * (x if n % 2 else 1)"""},
        ],
        "comparison": "Computing half twice (my_pow(x, n//2) * my_pow(x, n//2)) would bring back O(n). Reuse results.",
        "key_insight": "Divide the exponent, not the multiplications.",
        "edge_cases": ["n = 0", "Negative n", "Huge n"],
    },
    {
        "id": "REC-003", "title": "Tower of Hanoi Moves", "difficulty": "Medium",
        "pattern": "Recursion", "data_structure": "None",
        "prerequisites": ["Recursion"], "minutes": 20,
        "outcome": "Trust the recursive call: solve n by assuming n-1 is solved.",
        "source": "Classic puzzle",
        "description": "Move `n` disks from peg 'A' to peg 'C' using peg 'B', never placing a larger disk on a smaller "
                       "one. Return the list of moves as [disk, from, to] in order (disk 1 is the smallest).",
        "io": "Input: n (int). Output: list of [disk, from_peg, to_peg].",
        "constraints": "1 <= n <= 10",
        "hints": ["To move disk n, the n-1 smaller disks must first be out of the way on the spare peg."],
        "function": "hanoi",
        "signature": "def hanoi(n: int) -> list[list]:",
        "tests": [[[1], [[1, "A", "C"]]], [[2], [[1, "A", "B"], [2, "A", "C"], [1, "B", "C"]]],
                  [[3], [[1, "A", "C"], [2, "A", "B"], [1, "C", "B"], [3, "A", "C"], [1, "B", "A"], [2, "B", "C"], [1, "A", "C"]]]],
        "approaches": [
            {"name": "Recursive", "idea": "move(n-1, src→spare), move disk n, move(n-1, spare→dst).", "time": "O(2^n)", "space": "O(n)",
             "code": """def hanoi(n):
    moves = []

    def move(k, src, dst, spare):
        if k == 0:
            return
        move(k - 1, src, spare, dst)
        moves.append([k, src, dst])
        move(k - 1, spare, dst, src)

    move(n, 'A', 'C', 'B')
    return moves"""},
        ],
        "key_insight": "Define the function's contract precisely, then use it on smaller inputs.",
        "edge_cases": ["n = 1"],
    },
    {
        "id": "REC-004", "title": "Flatten a Nested List", "difficulty": "Easy",
        "pattern": "Recursion", "data_structure": "List",
        "prerequisites": ["Recursion"], "minutes": 15,
        "outcome": "Recurse over self-similar data structures.",
        "source": "Classic (related to LeetCode 341)",
        "description": "Given a list whose elements are integers or (arbitrarily nested) lists, return a flat list of "
                       "all integers in order.",
        "io": "Input: nested (list). Output: list[int].",
        "constraints": "Total integers <= 10^4; depth <= 50",
        "hints": ["For each element: if it's a list, flatten it recursively; otherwise append it."],
        "function": "flatten",
        "signature": "def flatten(nested: list) -> list[int]:",
        "tests": [[[[1, [2, [3, 4]], 5]], [1, 2, 3, 4, 5]], [[[[[[]]], 7]], [7]], [[[]], []]],
        "approaches": [
            {"name": "Recursive", "idea": "Extend with the flattened sublist.", "time": "O(total)", "space": "O(depth)",
             "code": """def flatten(nested):
    out = []
    for item in nested:
        if isinstance(item, list):
            out.extend(flatten(item))
        else:
            out.append(item)
    return out"""},
            {"name": "Explicit stack", "idea": "Iterate with a stack of iterators.", "time": "O(total)", "space": "O(depth)"},
        ],
        "key_insight": "Self-similar data → self-similar code.",
        "edge_cases": ["Empty sublists"],
    },
    {
        "id": "REC-005", "title": "Kth Symbol in Grammar", "difficulty": "Medium",
        "pattern": "Recursion", "data_structure": "None",
        "prerequisites": ["Recursion"], "minutes": 20,
        "outcome": "Derive a recursive relation instead of generating huge structures.",
        "source": "Classic (LeetCode 779)",
        "description": "Row 1 is '0'. Each next row replaces 0 with '01' and 1 with '10'. Return the k-th (1-indexed) "
                       "symbol of row n.",
        "io": "Input: n, k (int). Output: int (0 or 1).",
        "constraints": "1 <= n <= 30; 1 <= k <= 2^(n-1)",
        "hints": ["Row n has 2^(n-1) symbols — too many to build for n = 30.",
                  "Symbol k of row n comes from symbol ceil(k/2) of row n-1: same if k is odd, flipped if even."],
        "function": "kth_grammar",
        "signature": "def kth_grammar(n: int, k: int) -> int:",
        "tests": [[[1, 1], 0], [[2, 1], 0], [[2, 2], 1], [[4, 5], 1], [[30, 434991989], 0]],
        "approaches": [
            {"name": "Build rows", "idea": "Generate strings.", "time": "O(2^n)", "space": "O(2^n)"},
            {"name": "Recurse on the parent", "idea": "Parent symbol, flipped if k is even.", "time": "O(n)", "space": "O(n)",
             "code": """def kth_grammar(n, k):
    if n == 1:
        return 0
    parent = kth_grammar(n - 1, (k + 1) // 2)
    return parent if k % 2 else 1 - parent"""},
        ],
        "key_insight": "Ask 'where did this element come from?' rather than generating everything.",
        "edge_cases": ["n = 1"],
    },
    {
        "id": "REC-006", "title": "Different Ways to Add Parentheses", "difficulty": "Medium",
        "pattern": "Divide and Conquer", "also": ["Recursion"], "data_structure": "None",
        "prerequisites": ["Recursion"], "minutes": 30,
        "outcome": "Split at each operator, combine results of left and right subexpressions.",
        "source": "Classic (LeetCode 241)",
        "description": "Given an expression of numbers and '+', '-', '*', return all possible results from computing "
                       "all different groupings. Order of results does not matter.",
        "io": "Input: expression (str). Output: list[int] (any order, with repeats).",
        "constraints": "1 <= len(expression) <= 20",
        "hints": ["Every grouping has a LAST operator applied. Try each operator as the last one."],
        "function": "diff_ways_to_compute", "compare": "unordered",
        "signature": "def diff_ways_to_compute(expression: str) -> list[int]:",
        "tests": [[["2-1-1"], [0, 2]], [["2*3-4*5"], [-34, -14, -10, -10, 10]], [["11"], [11]]],
        "approaches": [
            {"name": "Divide at each operator (+ memo)", "idea": "Cartesian product of left and right results.", "time": "Catalan-number growth", "space": "Exponential",
             "code": """from functools import cache

def diff_ways_to_compute(expression):
    @cache
    def solve(expr):
        if expr.isdigit():
            return [int(expr)]
        out = []
        for i, ch in enumerate(expr):
            if ch in '+-*':
                for a in solve(expr[:i]):
                    for b in solve(expr[i + 1:]):
                        out.append(a + b if ch == '+' else a - b if ch == '-' else a * b)
        return out
    return solve(expression)"""},
        ],
        "key_insight": "Enumerate the top-level split; recursion handles everything inside.",
        "edge_cases": ["Single number"],
    },
    {
        "id": "REC-007", "title": "Josephus Circle Winner", "difficulty": "Medium",
        "pattern": "Recursion", "also": ["Queue / Deque"], "data_structure": "None",
        "prerequisites": ["Recursion", "Modular arithmetic"], "minutes": 25,
        "outcome": "Find a recurrence by relabelling positions after each elimination.",
        "source": "Classic (LeetCode 1823 - Find the Winner of the Circular Game)",
        "description": "n friends (1..n) sit in a circle. Starting at friend 1, count k friends clockwise (including the "
                       "start); the k-th leaves. Counting resumes from the next friend. Return the winner.",
        "io": "Input: n, k (int). Output: int.",
        "constraints": "1 <= k <= n <= 500",
        "hints": ["A deque simulation is O(n·k).",
                  "0-indexed: J(1) = 0; J(n) = (J(n-1) + k) % n. Answer = J(n) + 1."],
        "function": "find_the_winner",
        "signature": "def find_the_winner(n: int, k: int) -> int:",
        "tests": [[[5, 2], 3], [[6, 5], 1], [[1, 1], 1], [[7, 3], 4]],
        "approaches": [
            {"name": "Deque simulation", "idea": "Rotate k-1 times then pop.", "time": "O(n·k)", "space": "O(n)",
             "code": """from collections import deque

def find_the_winner(n, k):
    q = deque(range(1, n + 1))
    while len(q) > 1:
        q.rotate(-(k - 1))
        q.popleft()
    return q[0]"""},
            {"name": "Josephus recurrence", "idea": "Shift the winner's index after each removal.", "time": "O(n)", "space": "O(1)",
             "code": """def find_the_winner(n, k):
    winner = 0
    for size in range(2, n + 1):
        winner = (winner + k) % size
    return winner + 1"""},
        ],
        "key_insight": "After one elimination the problem is the same with n-1 people, just relabelled.",
        "edge_cases": ["n = 1", "k = 1"],
    },
    {
        "id": "REC-008", "title": "Predict the Winner", "difficulty": "Medium",
        "pattern": "Recursion", "also": ["Interval DP"], "data_structure": "None",
        "prerequisites": ["REC-001"], "minutes": 30,
        "outcome": "Model two-player optimal play as maximising score difference (minimax).",
        "source": "Classic (LeetCode 486)",
        "description": "Two players alternately take a number from either end of `nums`; both play optimally. Return "
                       "True if player 1 can end with a score >= player 2's score.",
        "io": "Input: nums (list[int]). Output: bool.",
        "constraints": "1 <= n <= 20",
        "hints": ["Let diff(i, j) = best (my score - opponent score) on nums[i..j] for the player to move.",
                  "diff(i, j) = max(nums[i] - diff(i+1, j), nums[j] - diff(i, j-1))."],
        "function": "predict_the_winner",
        "signature": "def predict_the_winner(nums: list[int]) -> bool:",
        "tests": [[[[1, 5, 2]], False], [[[1, 5, 233, 7]], True], [[[7]], True], [[[1, 1]], True]],
        "approaches": [
            {"name": "Minimax on score difference (memoised)", "idea": "Opponent's best becomes your negative.", "time": "O(n²)", "space": "O(n²)",
             "code": """from functools import cache

def predict_the_winner(nums):
    @cache
    def diff(i, j):
        if i == j:
            return nums[i]
        return max(nums[i] - diff(i + 1, j), nums[j] - diff(i, j - 1))
    return diff(0, len(nums) - 1) >= 0"""},
        ],
        "key_insight": "Zero-sum games: track the difference, negate on the opponent's turn.",
        "edge_cases": ["Single element", "Even length"],
    },
    {
        "id": "REC-009", "title": "Binary Strings Without Adjacent Ones", "difficulty": "Medium",
        "pattern": "Recursion", "also": ["Backtracking"], "data_structure": "String",
        "prerequisites": ["Recursion"], "minutes": 15,
        "outcome": "Generate combinatorial objects while pruning invalid prefixes.",
        "source": "Classic generation problem",
        "description": "Return all binary strings of length `n` with no two consecutive '1's, in lexicographic order.",
        "io": "Input: n (int). Output: list[str].",
        "constraints": "1 <= n <= 15",
        "hints": ["Build left to right; you may append '1' only if the last char is not '1'."],
        "function": "no_adjacent_ones",
        "signature": "def no_adjacent_ones(n: int) -> list[str]:",
        "tests": [[[1], ["0", "1"]], [[2], ["00", "01", "10"]], [[3], ["000", "001", "010", "100", "101"]]],
        "approaches": [
            {"name": "Recursive generation with pruning", "idea": "Branch on 0 always, on 1 only when allowed.", "time": "O(F(n) · n)", "space": "O(n)",
             "code": """def no_adjacent_ones(n):
    out = []

    def build(prefix):
        if len(prefix) == n:
            out.append(prefix)
            return
        build(prefix + '0')
        if not prefix or prefix[-1] != '1':
            build(prefix + '1')

    build('')
    return out"""},
        ],
        "key_insight": "Prune at the prefix level — never generate invalid strings.",
        "edge_cases": ["n = 1"],
    },
    {
        "id": "REC-010", "title": "Pascal's Triangle Row", "difficulty": "Easy",
        "pattern": "Recursion", "also": ["1D DP"], "data_structure": "Array",
        "prerequisites": ["Recursion"], "minutes": 10,
        "outcome": "Express each row in terms of the previous row.",
        "source": "Classic (LeetCode 119)",
        "description": "Return row `row_index` (0-indexed) of Pascal's triangle.",
        "io": "Input: row_index (int). Output: list[int].",
        "constraints": "0 <= row_index <= 33",
        "hints": ["row[i] = prev[i-1] + prev[i], with 1s at both ends."],
        "function": "get_row",
        "signature": "def get_row(row_index: int) -> list[int]:",
        "tests": [[[3], [1, 3, 3, 1]], [[0], [1]], [[1], [1, 1]], [[5], [1, 5, 10, 10, 5, 1]]],
        "approaches": [
            {"name": "Recursive on previous row", "idea": "Build from the row above.", "time": "O(n²)", "space": "O(n)",
             "code": """def get_row(row_index):
    if row_index == 0:
        return [1]
    prev = get_row(row_index - 1)
    return [1] + [prev[i - 1] + prev[i] for i in range(1, len(prev))] + [1]"""},
            {"name": "In-place right-to-left update", "idea": "Update from the right so values aren't overwritten early.", "time": "O(n²)", "space": "O(n)",
             "code": """def get_row(row_index):
    row = [1] * (row_index + 1)
    for r in range(2, row_index + 1):
        for i in range(r - 1, 0, -1):
            row[i] += row[i - 1]
    return row"""},
        ],
        "key_insight": "Updating right-to-left reuses one array — the same trick as 0/1 knapsack.",
        "edge_cases": ["Row 0"],
    },
]
