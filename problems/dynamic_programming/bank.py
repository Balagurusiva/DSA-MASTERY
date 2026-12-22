"""Dynamic programming: 1D, 2D grid/string, knapsack, state machine, interval, tree and graph DP.

For each problem, practise stating: (1) the state, (2) the transition,
(3) base cases, (4) evaluation order, (5) where the answer lives.
"""

PROBLEMS = [
    {
        "id": "DPR-001", "title": "Climbing Stairs", "difficulty": "Easy",
        "pattern": "1D DP", "data_structure": "Array",
        "prerequisites": ["REC-001"], "minutes": 10,
        "outcome": "Define a state (ways to reach step i) and a transition from smaller states.",
        "source": "Classic (LeetCode 70)",
        "description": "You climb 1 or 2 steps at a time. Return the number of distinct ways to reach step n.",
        "io": "Input: n (int). Output: int.",
        "constraints": "1 <= n <= 45",
        "hints": ["The last move was a 1-step or a 2-step. So ways(n) = ways(n-1) + ways(n-2)."],
        "function": "climb_stairs",
        "signature": "def climb_stairs(n: int) -> int:",
        "tests": [[[2], 2], [[3], 3], [[1], 1], [[45], 1836311903]],
        "approaches": [
            {"name": "Plain recursion", "idea": "Exponential tree.", "time": "O(2^n)", "space": "O(n)"},
            {"name": "Bottom-up with two variables", "idea": "Only the last two states matter.", "time": "O(n)", "space": "O(1)",
             "code": """def climb_stairs(n):
    a, b = 1, 1          # ways(0), ways(1)
    for _ in range(n - 1):
        a, b = b, a + b
    return b"""},
        ],
        "comparison": "DP = recursion + caching. When a state depends only on a fixed window of previous states, "
                      "keep just that window (space optimisation).",
        "key_insight": "Classify by the LAST decision to find the transition.",
        "edge_cases": ["n = 1"],
    },
    {
        "id": "DPR-002", "title": "House Robber", "difficulty": "Medium",
        "pattern": "1D DP", "data_structure": "Array",
        "prerequisites": ["DPR-001"], "minutes": 20,
        "outcome": "Model 'take or skip' decisions with adjacency constraints.",
        "source": "Classic (LeetCode 198)",
        "description": "Houses in a line hold `nums[i]` money. You cannot rob two adjacent houses. Return the maximum you can rob.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 100",
        "hints": ["dp[i] = best using houses 0..i.", "Either skip house i (dp[i-1]) or rob it (dp[i-2] + nums[i])."],
        "function": "rob",
        "signature": "def rob(nums: list[int]) -> int:",
        "tests": [[[[1, 2, 3, 1]], 4], [[[2, 7, 9, 3, 1]], 12], [[[5]], 5], [[[2, 1, 1, 2]], 4]],
        "approaches": [
            {"name": "Memoised recursion", "idea": "best(i) = max(best(i+1), nums[i] + best(i+2)).", "time": "O(n)", "space": "O(n)",
             "code": """from functools import cache

def rob(nums):
    @cache
    def best(i):
        if i >= len(nums):
            return 0
        return max(best(i + 1), nums[i] + best(i + 2))
    return best(0)"""},
            {"name": "Bottom-up O(1) space", "idea": "Rolling two values.", "time": "O(n)", "space": "O(1)",
             "code": """def rob(nums):
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1"""},
        ],
        "comparison": "Greedy (rob every other house, or the largest first) fails: [2, 1, 1, 2]. DP considers both choices at each step.",
        "key_insight": "Take/skip with a constraint → dp[i] = max(skip, take + compatible state).",
        "edge_cases": ["Single house", "Greedy counter-examples"],
    },
    {
        "id": "DPR-003", "title": "House Robber in a Circle", "difficulty": "Medium",
        "pattern": "1D DP", "data_structure": "Array",
        "prerequisites": ["DPR-002"], "minutes": 20,
        "outcome": "Break a circular constraint into two linear subproblems.",
        "source": "Classic (LeetCode 213)",
        "description": "Same as House Robber, but houses are arranged in a circle (first and last are adjacent).",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 100",
        "hints": ["You can't take both the first and last house: solve nums[1:] and nums[:-1] linearly."],
        "function": "rob_circle",
        "signature": "def rob_circle(nums: list[int]) -> int:",
        "tests": [[[[2, 3, 2]], 3], [[[1, 2, 3, 1]], 4], [[[1, 2, 3]], 3], [[[7]], 7]],
        "approaches": [
            {"name": "Two linear runs", "idea": "Exclude first or exclude last.", "time": "O(n)", "space": "O(1)",
             "code": """def rob_circle(nums):
    def linear(arr):
        prev2 = prev1 = 0
        for x in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1
    if len(nums) == 1:
        return nums[0]
    return max(linear(nums[1:]), linear(nums[:-1]))"""},
        ],
        "key_insight": "Circular → case-split on the element that closes the loop.",
        "edge_cases": ["Single house"],
    },
    {
        "id": "DPR-004", "title": "Coin Change (Fewest Coins)", "difficulty": "Medium",
        "pattern": "Knapsack DP", "also": ["Graph BFS"], "data_structure": "Array",
        "prerequisites": ["DPR-001"], "minutes": 25,
        "outcome": "Unbounded knapsack minimisation: dp[a] = 1 + min(dp[a - coin]).",
        "source": "Classic (LeetCode 322)",
        "description": "Return the fewest coins (unlimited supply of each denomination in `coins`) that make `amount`, or -1.",
        "io": "Input: coins (list[int]), amount (int). Output: int.",
        "constraints": "1 <= len(coins) <= 12; 0 <= amount <= 10^4",
        "hints": ["Greedy (largest coin first) fails for coins [1, 3, 4], amount 6.",
                  "dp[a] = fewest coins for amount a; try every coin as the last coin."],
        "function": "coin_change",
        "signature": "def coin_change(coins: list[int], amount: int) -> int:",
        "tests": [[[[1, 2, 5], 11], 3], [[[2], 3], -1], [[[1], 0], 0], [[[1, 3, 4], 6], 2]],
        "approaches": [
            {"name": "Greedy largest coin", "idea": "Fails in general.", "time": "O(amount)", "space": "O(1)"},
            {"name": "Bottom-up DP", "idea": "dp over amounts 0..amount.", "time": "O(amount · coins)", "space": "O(amount)",
             "code": """def coin_change(coins, amount):
    INF = amount + 1
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] != INF else -1"""},
            {"name": "BFS over amounts", "idea": "Fewest coins = shortest path from 0 to amount.", "time": "O(amount · coins)", "space": "O(amount)"},
        ],
        "comparison": "Greedy only works for 'canonical' coin systems. DP checks every possible last coin. The BFS view "
                      "shows 'minimum number of steps' problems are shortest paths.",
        "key_insight": "Minimum count with unlimited items → unbounded knapsack min-DP.",
        "edge_cases": ["amount = 0", "Impossible amount"],
    },
    {
        "id": "DPR-005", "title": "Coin Change Combinations Count", "difficulty": "Medium",
        "pattern": "Knapsack DP", "data_structure": "Array",
        "prerequisites": ["DPR-004"], "minutes": 25,
        "outcome": "Understand why loop order (coins outer) counts combinations, not permutations.",
        "source": "Classic (LeetCode 518 - Coin Change II)",
        "description": "Return the number of combinations of coins (unlimited supply) that sum to `amount`. Order doesn't matter.",
        "io": "Input: amount (int), coins (list[int]). Output: int.",
        "constraints": "0 <= amount <= 5000",
        "hints": ["Process coins one at a time in the OUTER loop so each combination is counted once, in coin order."],
        "function": "change",
        "signature": "def change(amount: int, coins: list[int]) -> int:",
        "tests": [[[5, [1, 2, 5]], 4], [[3, [2]], 0], [[10, [10]], 1], [[0, [7]], 1]],
        "approaches": [
            {"name": "Unbounded knapsack count", "idea": "dp[a] += dp[a - coin], coins outer loop.", "time": "O(amount · coins)", "space": "O(amount)",
             "code": """def change(amount, coins):
    dp = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] += dp[a - c]
    return dp[amount]"""},
        ],
        "comparison": "Swapping the loops (amount outer, coins inner) counts ordered sequences (1+2 and 2+1 separately) — "
                      "that's 'Combination Sum IV'. Loop order encodes whether order matters.",
        "key_insight": "Items in the outer loop → combinations; amounts outer → permutations.",
        "edge_cases": ["amount = 0 → 1 way (empty combination)"],
    },
    {
        "id": "DPR-006", "title": "Longest Increasing Subsequence", "difficulty": "Medium",
        "pattern": "1D DP", "also": ["Binary Search"], "data_structure": "Array",
        "prerequisites": ["DPR-002", "BSR-002"], "minutes": 30,
        "outcome": "O(n²) DP, then the patience-sorting O(n log n) refinement.",
        "source": "Classic (LeetCode 300)",
        "description": "Return the length of the longest strictly increasing subsequence of `nums`.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 2500",
        "hints": ["dp[i] = LIS ending at i = 1 + max(dp[j]) for j < i with nums[j] < nums[i].",
                  "Faster: tails[k] = smallest possible tail of an increasing subsequence of length k+1; binary search it."],
        "function": "length_of_lis",
        "signature": "def length_of_lis(nums: list[int]) -> int:",
        "tests": [[[[10, 9, 2, 5, 3, 7, 101, 18]], 4], [[[0, 1, 0, 3, 2, 3]], 4], [[[7, 7, 7, 7]], 1], [[[5]], 1]],
        "approaches": [
            {"name": "O(n²) DP", "idea": "LIS ending at each index.", "time": "O(n²)", "space": "O(n)",
             "code": """def length_of_lis(nums):
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)"""},
            {"name": "Tails + binary search", "idea": "Replace the first tail >= x.", "time": "O(n log n)", "space": "O(n)",
             "code": """from bisect import bisect_left

def length_of_lis(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)"""},
        ],
        "comparison": "The tails array is not an actual subsequence; it stores the best (smallest) ending for each "
                      "length, which keeps it sorted and binary-searchable.",
        "key_insight": "'Ending at i' states are the classic way to model subsequences.",
        "edge_cases": ["Duplicates (strictly increasing → bisect_left)"],
    },
    {
        "id": "DPR-007", "title": "Word Break", "difficulty": "Medium",
        "pattern": "1D DP", "also": ["Trie", "Graph BFS"], "data_structure": "HashSet",
        "prerequisites": ["DPR-001", "HashSet"], "minutes": 25,
        "outcome": "Prefix DP over string positions: dp[i] = can split s[:i].",
        "source": "Classic (LeetCode 139)",
        "description": "Return True if `s` can be segmented into a sequence of words from `word_dict` (words reusable).",
        "io": "Input: s (str), word_dict (list[str]). Output: bool.",
        "constraints": "1 <= len(s) <= 300; 1 <= len(word_dict) <= 1000",
        "hints": ["dp[i] is True if some j < i has dp[j] True and s[j:i] in the dictionary."],
        "function": "word_break",
        "signature": "def word_break(s: str, word_dict: list[str]) -> bool:",
        "tests": [[["leetcode", ["leet", "code"]], True], [["applepenapple", ["apple", "pen"]], True], [["catsandog", ["cats", "dog", "sand", "and", "cat"]], False]],
        "approaches": [
            {"name": "Backtracking", "idea": "Try every prefix recursively — exponential without memo.", "time": "O(2^n)", "space": "O(n)"},
            {"name": "Prefix DP", "idea": "Check word lengths ending at i.", "time": "O(n · L)", "space": "O(n)",
             "code": """def word_break(s, word_dict):
    words = set(word_dict)
    lengths = {len(w) for w in words}
    dp = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        dp[i] = any(l <= i and dp[i - l] and s[i - l:i] in words for l in lengths)
    return dp[-1]"""},
        ],
        "key_insight": "Segmentation problems → dp over prefix lengths.",
        "edge_cases": ["Words reused", "Overlapping words"],
    },
    {
        "id": "DPR-008", "title": "Decode Ways", "difficulty": "Medium",
        "pattern": "1D DP", "data_structure": "String",
        "prerequisites": ["DPR-001"], "minutes": 25,
        "outcome": "Count decodings with conditional transitions (single vs double digit).",
        "source": "Classic (LeetCode 91)",
        "description": "Letters map to numbers A=1 ... Z=26. Given a digit string `s`, return the number of ways to decode it.",
        "io": "Input: s (str). Output: int.",
        "constraints": "1 <= len(s) <= 100",
        "hints": ["dp[i] = ways to decode s[:i].", "Add dp[i-1] if s[i-1] != '0'; add dp[i-2] if s[i-2:i] is 10..26."],
        "function": "num_decodings",
        "signature": "def num_decodings(s: str) -> int:",
        "tests": [[["12"], 2], [["226"], 3], [["06"], 0], [["10"], 1], [["2101"], 1]],
        "approaches": [
            {"name": "Rolling DP", "idea": "Two previous counts.", "time": "O(n)", "space": "O(1)",
             "code": """def num_decodings(s):
    prev2, prev1 = 1, 1 if s[0] != '0' else 0
    for i in range(2, len(s) + 1):
        cur = 0
        if s[i - 1] != '0':
            cur += prev1
        if 10 <= int(s[i - 2:i]) <= 26:
            cur += prev2
        prev2, prev1 = prev1, cur
    return prev1"""},
        ],
        "key_insight": "Same skeleton as Climbing Stairs, with validity conditions on each step.",
        "edge_cases": ["Leading zero", "'0' that can't pair ('30')"],
    },
    {
        "id": "DPR-009", "title": "Unique Grid Paths", "difficulty": "Medium",
        "pattern": "2D DP", "data_structure": "2D Array",
        "prerequisites": ["DPR-001"], "minutes": 15,
        "outcome": "Grid DP: each cell's value comes from top and left.",
        "source": "Classic (LeetCode 62)",
        "description": "A robot moves only right or down from the top-left to the bottom-right of an m×n grid. Count the unique paths.",
        "io": "Input: m, n (int). Output: int.",
        "constraints": "1 <= m, n <= 100",
        "hints": ["paths[r][c] = paths[r-1][c] + paths[r][c-1].", "One row of memory is enough."],
        "function": "unique_paths",
        "signature": "def unique_paths(m: int, n: int) -> int:",
        "tests": [[[3, 7], 28], [[3, 2], 3], [[1, 1], 1]],
        "approaches": [
            {"name": "1-row DP", "idea": "row[c] += row[c-1].", "time": "O(m·n)", "space": "O(n)",
             "code": """def unique_paths(m, n):
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]"""},
            {"name": "Combinatorics", "idea": "C(m+n-2, m-1).", "time": "O(min(m, n))", "space": "O(1)",
             "code": """from math import comb

def unique_paths(m, n):
    return comb(m + n - 2, m - 1)"""},
        ],
        "key_insight": "Grid DP with dependencies only on previous row → 1D array.",
        "edge_cases": ["Single row or column"],
    },
    {
        "id": "DPR-010", "title": "Minimum Path Sum", "difficulty": "Medium",
        "pattern": "2D DP", "data_structure": "2D Array",
        "prerequisites": ["DPR-009"], "minutes": 15,
        "outcome": "Grid DP for minimisation with boundary handling.",
        "source": "Classic (LeetCode 64)",
        "description": "Find a top-left to bottom-right path (moving right or down) minimising the sum of the cells on it.",
        "io": "Input: grid (list[list[int]]). Output: int.",
        "constraints": "1 <= m, n <= 200; values >= 0",
        "hints": ["cost[r][c] = grid[r][c] + min(cost from top, cost from left)."],
        "function": "min_path_sum",
        "signature": "def min_path_sum(grid: list[list[int]]) -> int:",
        "tests": [[[[[1, 3, 1], [1, 5, 1], [4, 2, 1]]], 7], [[[[1, 2, 3], [4, 5, 6]]], 12], [[[[5]]], 5]],
        "approaches": [
            {"name": "1-row DP", "idea": "Boundary uses only one neighbour.", "time": "O(m·n)", "space": "O(n)",
             "code": """def min_path_sum(grid):
    m, n = len(grid), len(grid[0])
    dp = [float('inf')] * n
    dp[0] = 0
    for r in range(m):
        dp[0] += grid[r][0]
        for c in range(1, n):
            dp[c] = grid[r][c] + min(dp[c], dp[c - 1])
    return dp[-1]"""},
        ],
        "key_insight": "Set impossible states to infinity so min() handles boundaries.",
        "edge_cases": ["Single cell"],
    },
    {
        "id": "DPR-011", "title": "Longest Common Subsequence", "difficulty": "Medium",
        "pattern": "2D DP", "data_structure": "2D Array",
        "prerequisites": ["DPR-009"], "minutes": 25,
        "outcome": "The canonical two-string DP: dp[i][j] over prefixes.",
        "source": "Classic (LeetCode 1143)",
        "description": "Return the length of the longest common subsequence of `text1` and `text2`.",
        "io": "Input: text1, text2 (str). Output: int.",
        "constraints": "1 <= lengths <= 1000",
        "hints": ["dp[i][j] = LCS of text1[:i] and text2[:j].",
                  "If last chars match: 1 + dp[i-1][j-1]; else max(dp[i-1][j], dp[i][j-1])."],
        "function": "longest_common_subsequence",
        "signature": "def longest_common_subsequence(text1: str, text2: str) -> int:",
        "tests": [[["abcde", "ace"], 3], [["abc", "abc"], 3], [["abc", "def"], 0], [["bsbininm", "jmjkbkjkv"], 1]],
        "approaches": [
            {"name": "Recursion", "idea": "Branch on mismatch.", "time": "O(2^(m+n))", "space": "O(m+n)"},
            {"name": "2D table", "idea": "Prefix-by-prefix.", "time": "O(m·n)", "space": "O(m·n)",
             "code": """def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]"""},
        ],
        "comparison": "Two sequences → state (i, j) over prefixes. Rolling arrays reduce space to O(min(m, n)).",
        "key_insight": "Two strings → dp[i][j] on prefixes, decide on the last characters.",
        "edge_cases": ["No common characters"],
    },
    {
        "id": "DPR-012", "title": "Edit Distance", "difficulty": "Hard",
        "pattern": "2D DP", "data_structure": "2D Array",
        "prerequisites": ["DPR-011"], "minutes": 35,
        "outcome": "Model three operations as three transitions on the prefix table.",
        "source": "Classic (LeetCode 72)",
        "description": "Return the minimum number of insertions, deletions and substitutions to convert `word1` into `word2`.",
        "io": "Input: word1, word2 (str). Output: int.",
        "constraints": "0 <= lengths <= 500",
        "hints": ["dp[i][j] = cost to convert word1[:i] to word2[:j].",
                  "Base: dp[i][0] = i, dp[0][j] = j. Match → dp[i-1][j-1]; else 1 + min(insert, delete, replace)."],
        "function": "min_distance",
        "signature": "def min_distance(word1: str, word2: str) -> int:",
        "tests": [[["horse", "ros"], 3], [["intention", "execution"], 5], [["", "abc"], 3], [["same", "same"], 0]],
        "approaches": [
            {"name": "2D DP", "idea": "Insert = dp[i][j-1], delete = dp[i-1][j], replace = dp[i-1][j-1].", "time": "O(m·n)", "space": "O(m·n)",
             "code": """def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i][j - 1], dp[i - 1][j], dp[i - 1][j - 1])
    return dp[m][n]"""},
        ],
        "key_insight": "Each allowed operation becomes one transition.",
        "edge_cases": ["Empty strings"],
    },
    {
        "id": "DPR-013", "title": "Partition Equal Subset Sum", "difficulty": "Medium",
        "pattern": "Knapsack DP", "data_structure": "Array",
        "prerequisites": ["DPR-004"], "minutes": 25,
        "outcome": "Reduce to subset-sum (0/1 knapsack feasibility) and iterate sums backwards.",
        "source": "Classic (LeetCode 416)",
        "description": "Return True if `nums` can be split into two subsets with equal sums.",
        "io": "Input: nums (list[int]). Output: bool.",
        "constraints": "1 <= n <= 200; 1 <= nums[i] <= 100",
        "hints": ["Target = total / 2 (odd total → False).",
                  "can[s] = some subset sums to s. Update s from high to low so each number is used once."],
        "function": "can_partition",
        "signature": "def can_partition(nums: list[int]) -> bool:",
        "tests": [[[[1, 5, 11, 5]], True], [[[1, 2, 3, 5]], False], [[[2, 2]], True], [[[1]], False]],
        "approaches": [
            {"name": "1D 0/1 knapsack (backwards)", "idea": "Iterate sums descending.", "time": "O(n · target)", "space": "O(target)",
             "code": """def can_partition(nums):
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    can = [True] + [False] * target
    for x in nums:
        for s in range(target, x - 1, -1):
            can[s] = can[s] or can[s - x]
    return can[target]"""},
            {"name": "Set of reachable sums", "idea": "sums |= {s + x for s in sums}.", "time": "O(n · target)", "space": "O(target)",
             "code": """def can_partition(nums):
    total = sum(nums)
    if total % 2:
        return False
    sums = {0}
    for x in nums:
        sums |= {s + x for s in sums}
    return total // 2 in sums"""},
        ],
        "comparison": "Iterating sums forwards would reuse the same item (unbounded knapsack). Backwards guarantees "
                      "can[s - x] still reflects the previous item set.",
        "key_insight": "0/1 items → iterate capacity backwards; unbounded → forwards.",
        "edge_cases": ["Odd total", "Single element"],
    },
    {
        "id": "DPR-014", "title": "Target Sum With Signs", "difficulty": "Medium",
        "pattern": "Knapsack DP", "data_structure": "Array",
        "prerequisites": ["DPR-013"], "minutes": 30,
        "outcome": "Transform a sign-assignment problem into subset-sum counting with algebra.",
        "source": "Classic (LeetCode 494)",
        "description": "Put '+' or '-' before each number in `nums`. Return the number of assignments that evaluate to `target`.",
        "io": "Input: nums (list[int]), target (int). Output: int.",
        "constraints": "1 <= n <= 20; 0 <= nums[i] <= 1000",
        "hints": ["Let P = sum of '+' numbers. P - (total - P) = target ⇒ P = (total + target) / 2.",
                  "Count subsets summing to P."],
        "function": "find_target_sum_ways",
        "signature": "def find_target_sum_ways(nums: list[int], target: int) -> int:",
        "tests": [[[[1, 1, 1, 1, 1], 3], 5], [[[1], 1], 1], [[[1], 2], 0], [[[0, 0, 1], 1], 4]],
        "approaches": [
            {"name": "Brute force signs", "idea": "2^n assignments.", "time": "O(2^n)", "space": "O(n)"},
            {"name": "Subset-sum count", "idea": "Algebraic transform + 0/1 knapsack count.", "time": "O(n · P)", "space": "O(P)",
             "code": """def find_target_sum_ways(nums, target):
    total = sum(nums)
    if abs(target) > total or (total + target) % 2:
        return 0
    p = (total + target) // 2
    dp = [1] + [0] * p
    for x in nums:
        for s in range(p, x - 1, -1):
            dp[s] += dp[s - x]
    return dp[p]"""},
        ],
        "comparison": "A hash map of (index, running sum) memoisation also works in O(n · total). The algebra trick is "
                      "the elegant optimisation — always try rewriting the equation.",
        "key_insight": "Rewrite the objective algebraically to reach a known pattern.",
        "edge_cases": ["Zeros double the count", "Unreachable target"],
    },
    {
        "id": "DPR-015", "title": "0/1 Knapsack", "difficulty": "Medium",
        "pattern": "Knapsack DP", "data_structure": "Array",
        "prerequisites": ["DPR-013"], "minutes": 25,
        "outcome": "Master the canonical knapsack: maximise value under a weight capacity.",
        "source": "Classic textbook problem",
        "description": "Item i has weights[i] and values[i]. Each item can be taken at most once. Return the maximum "
                       "total value with total weight <= capacity.",
        "io": "Input: weights, values (list[int]), capacity (int). Output: int.",
        "constraints": "1 <= n <= 100; 1 <= capacity <= 10^4",
        "hints": ["dp[c] = best value with capacity c using items so far.", "For each item, update c from capacity down to weight."],
        "function": "knapsack",
        "signature": "def knapsack(weights: list[int], values: list[int], capacity: int) -> int:",
        "tests": [[[[1, 3, 4, 5], [1, 4, 5, 7], 7], 9], [[[10, 20, 30], [60, 100, 120], 50], 220], [[[5], [10], 4], 0]],
        "approaches": [
            {"name": "2D table", "idea": "dp[i][c] over items and capacities.", "time": "O(n · C)", "space": "O(n · C)"},
            {"name": "1D backwards", "idea": "Rolling array.", "time": "O(n · C)", "space": "O(C)",
             "code": """def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]"""},
        ],
        "comparison": "Greedy by value/weight ratio is only optimal for the fractional version.",
        "key_insight": "State = (items considered, capacity used); decision = take or skip.",
        "edge_cases": ["No item fits"],
    },
    {
        "id": "DPR-016", "title": "House Robber on a Tree", "difficulty": "Medium",
        "pattern": "Tree DP", "data_structure": "Binary Tree",
        "prerequisites": ["DPR-002", "TRE-005"], "minutes": 30,
        "outcome": "Return a pair (rob this node, skip this node) from each subtree.",
        "source": "Classic (LeetCode 337 - House Robber III)",
        "description": "Houses form a binary tree; robbing two directly-linked houses alerts the police. Return the maximum amount you can rob.",
        "io": "Input: root (tree). Output: int.",
        "constraints": "1 <= nodes <= 10^4",
        "hints": ["For each node compute (best if robbed, best if not robbed).",
                  "robbed = val + left.not + right.not; not_robbed = max(left) + max(right)."],
        "function": "rob_tree", "arg_types": ["tree"],
        "signature": "def rob_tree(root: Optional[TreeNode]) -> int:",
        "tests": [[[[3, 2, 3, None, 3, None, 1]], 7], [[[3, 4, 5, 1, 3, None, 1]], 9], [[[1]], 1]],
        "approaches": [
            {"name": "Memoised recursion on nodes", "idea": "Grandchildren vs children.", "time": "O(n)", "space": "O(n)"},
            {"name": "Post-order returning pairs", "idea": "No memo needed.", "time": "O(n)", "space": "O(h)",
             "code": """def rob_tree(root):
    def dfs(node):
        if not node:
            return (0, 0)          # (rob, skip)
        l, r = dfs(node.left), dfs(node.right)
        rob = node.val + l[1] + r[1]
        skip = max(l) + max(r)
        return (rob, skip)
    return max(dfs(root))"""},
        ],
        "key_insight": "Tree DP: each subtree returns a small tuple of states to its parent.",
        "edge_cases": ["Single node", "Skipping two levels in a row is allowed"],
    },
    {
        "id": "DPR-017", "title": "Longest Increasing Path in a Matrix", "difficulty": "Hard",
        "pattern": "Graph DP / Memoized DFS", "also": ["Topological Sort"], "data_structure": "Grid Graph",
        "prerequisites": ["GRA-001", "DPR-006"], "minutes": 35,
        "outcome": "Memoised DFS on a DAG: strictly increasing edges can't form cycles.",
        "source": "Classic (LeetCode 329)",
        "description": "Return the length of the longest strictly increasing path in `matrix`, moving in 4 directions.",
        "io": "Input: matrix (list[list[int]]). Output: int.",
        "constraints": "1 <= m, n <= 200",
        "hints": ["No visited set is needed — why? (You can't return to a smaller value.)",
                  "longest(r, c) = 1 + max(longest(neighbour)) over larger neighbours; memoise."],
        "function": "longest_increasing_path",
        "signature": "def longest_increasing_path(matrix: list[list[int]]) -> int:",
        "tests": [[[[[9, 9, 4], [6, 6, 8], [2, 1, 1]]], 4], [[[[3, 4, 5], [3, 2, 6], [2, 2, 1]]], 4], [[[[1]]], 1]],
        "approaches": [
            {"name": "DFS from every cell", "idea": "Exponential without memo.", "time": "Exponential", "space": "O(m·n)"},
            {"name": "Memoised DFS", "idea": "Each cell's answer computed once.", "time": "O(m·n)", "space": "O(m·n)",
             "code": """from functools import cache

def longest_increasing_path(matrix):
    m, n = len(matrix), len(matrix[0])

    @cache
    def longest(r, c):
        best = 1
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + longest(nr, nc))
        return best

    return max(longest(r, c) for r in range(m) for c in range(n))"""},
            {"name": "Topological sort by layers", "idea": "Peel cells with no smaller neighbour; count layers.", "time": "O(m·n)", "space": "O(m·n)"},
        ],
        "comparison": "Memoised DFS is valid only on DAGs; the 'strictly increasing' rule guarantees acyclicity.",
        "key_insight": "DP on a DAG = memoised DFS (or topological order).",
        "edge_cases": ["All equal values"],
    },
    {
        "id": "DPR-018", "title": "Stock Trading With Cooldown", "difficulty": "Medium",
        "pattern": "State Machine DP", "data_structure": "Array",
        "prerequisites": ["ARR-004", "DPR-002"], "minutes": 30,
        "outcome": "Model the problem as states (hold, sold, rest) with daily transitions.",
        "source": "Classic (LeetCode 309)",
        "description": "You may trade many times but must sell before buying again, and after selling you must wait one "
                       "day (cooldown) before buying. Return the maximum profit.",
        "io": "Input: prices (list[int]). Output: int.",
        "constraints": "1 <= n <= 5000",
        "hints": ["States per day: hold (own a stock), sold (just sold today), rest (no stock, free to buy).",
                  "hold = max(hold, rest - p); sold = hold + p; rest = max(rest, sold_previous)."],
        "function": "max_profit_cooldown",
        "signature": "def max_profit_cooldown(prices: list[int]) -> int:",
        "tests": [[[[1, 2, 3, 0, 2]], 3], [[[1]], 0], [[[6, 1, 3, 2, 4, 7]], 6]],
        "approaches": [
            {"name": "State machine DP", "idea": "Three rolling states.", "time": "O(n)", "space": "O(1)",
             "code": """def max_profit_cooldown(prices):
    hold, sold, rest = float('-inf'), 0, 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)"""},
        ],
        "key_insight": "Rules about what you can do 'next' → explicit state machine.",
        "edge_cases": ["Single day", "Falling prices"],
    },
    {
        "id": "DPR-019", "title": "Burst Balloons", "difficulty": "Hard",
        "pattern": "Interval DP", "also": ["Divide and Conquer"], "data_structure": "2D Array",
        "prerequisites": ["DPR-012", "REC-008"], "minutes": 45,
        "outcome": "Interval DP choosing the LAST action in a range to make subproblems independent.",
        "source": "Classic (LeetCode 312)",
        "description": "Bursting balloon i earns nums[left] × nums[i] × nums[right] where left/right are its current "
                       "neighbours (out-of-bounds count as 1). Return the maximum coins from bursting all balloons.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 300",
        "hints": ["Choosing the FIRST balloon to burst makes neighbours change unpredictably.",
                  "Choose the LAST balloon k to burst in (i, j): its neighbours are then exactly i and j.",
                  "dp[i][j] = max over k of dp[i][k] + dp[k][j] + v[i]·v[k]·v[j] (padded with 1s)."],
        "function": "max_coins",
        "signature": "def max_coins(nums: list[int]) -> int:",
        "tests": [[[[3, 1, 5, 8]], 167], [[[1, 5]], 10], [[[7]], 7]],
        "approaches": [
            {"name": "Try every order", "idea": "n! orders.", "time": "O(n!)", "space": "O(n)"},
            {"name": "Interval DP (last burst)", "idea": "Open intervals (i, j) on padded array.", "time": "O(n³)", "space": "O(n²)",
             "code": """def max_coins(nums):
    v = [1] + nums + [1]
    n = len(v)
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for i in range(n - length):
            j = i + length
            for k in range(i + 1, j):
                dp[i][j] = max(dp[i][j], dp[i][k] + dp[k][j] + v[i] * v[k] * v[j])
    return dp[0][n - 1]"""},
        ],
        "comparison": "Thinking 'last' instead of 'first' is the key reframing: it fixes the boundary conditions of "
                      "both subintervals so they become independent.",
        "key_insight": "If first-choice subproblems interact, try deciding the LAST choice.",
        "edge_cases": ["Single balloon"],
    },
]
