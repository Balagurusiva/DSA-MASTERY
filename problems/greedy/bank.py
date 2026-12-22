"""Greedy: locally optimal choices with exchange-argument proofs; reachability; two-pass constraints."""

PROBLEMS = [
    {
        "id": "GRD-001", "title": "Assign Cookies", "difficulty": "Easy",
        "pattern": "Greedy", "also": ["Two Pointers", "Sorting"], "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 10,
        "outcome": "Match smallest sufficient resources to the least demanding consumers.",
        "source": "Classic (LeetCode 455)",
        "description": "Child i is content with a cookie of size >= greed[i]. Each child gets at most one cookie. Return "
                       "the maximum number of content children.",
        "io": "Input: greed, cookies (list[int]). Output: int.",
        "constraints": "1 <= lengths <= 3·10^4",
        "hints": ["Sort both. Give each child the smallest cookie that satisfies them."],
        "function": "find_content_children",
        "signature": "def find_content_children(greed: list[int], cookies: list[int]) -> int:",
        "tests": [[[[1, 2, 3], [1, 1]], 1], [[[1, 2], [1, 2, 3]], 2], [[[10, 9, 8, 7], [5, 6, 7, 8]], 2]],
        "approaches": [
            {"name": "Sort + two pointers", "idea": "Advance child only when satisfied.", "time": "O(n log n + m log m)", "space": "O(1)",
             "code": """def find_content_children(greed, cookies):
    greed.sort()
    cookies.sort()
    child = 0
    for c in cookies:
        if child < len(greed) and c >= greed[child]:
            child += 1
    return child"""},
        ],
        "comparison": "Exchange argument: giving a bigger cookie than necessary never helps, and serving the least "
                      "greedy child first leaves the most options.",
        "key_insight": "Greedy matching after sorting both sides.",
        "edge_cases": ["No cookies"],
    },
    {
        "id": "GRD-002", "title": "Jump Game (Reachability)", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["1D DP"], "data_structure": "Array",
        "prerequisites": ["Arrays"], "minutes": 15,
        "outcome": "Track the furthest reachable index instead of exploring every jump.",
        "source": "Classic (LeetCode 55)",
        "description": "nums[i] is the maximum jump length from i. Starting at index 0, return True if you can reach the last index.",
        "io": "Input: nums (list[int]). Output: bool.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Keep `reach` = furthest index reachable so far. If i > reach, you're stuck."],
        "function": "can_jump",
        "signature": "def can_jump(nums: list[int]) -> bool:",
        "tests": [[[[2, 3, 1, 1, 4]], True], [[[3, 2, 1, 0, 4]], False], [[[0]], True], [[[2, 0, 0]], True]],
        "approaches": [
            {"name": "DP reachable[i]", "idea": "Mark every reachable index.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Greedy furthest reach", "idea": "One pass.", "time": "O(n)", "space": "O(1)",
             "code": """def can_jump(nums):
    reach = 0
    for i, x in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + x)
    return True"""},
        ],
        "comparison": "Reachable indices always form a prefix [0, reach], so one number summarises the whole DP table.",
        "key_insight": "If the DP state collapses to a single number, it's a greedy.",
        "edge_cases": ["Single element", "Zero at the start"],
    },
    {
        "id": "GRD-003", "title": "Minimum Jumps to End", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Graph BFS"], "data_structure": "Array",
        "prerequisites": ["GRD-002"], "minutes": 25,
        "outcome": "Implicit BFS by levels: each 'level' is the range reachable with j jumps.",
        "source": "Classic (LeetCode 45 - Jump Game II)",
        "description": "Same jumps as Jump Game, and the end is always reachable. Return the minimum number of jumps to reach the last index.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Indices reachable with j jumps form a window [start, end].",
                  "The next window ends at the furthest reach from the current window."],
        "function": "jump",
        "signature": "def jump(nums: list[int]) -> int:",
        "tests": [[[[2, 3, 1, 1, 4]], 2], [[[2, 3, 0, 1, 4]], 2], [[[0]], 0], [[[1, 2, 3]], 2]],
        "approaches": [
            {"name": "DP", "idea": "dp[i] = min jumps to i.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Greedy BFS windows", "idea": "Count window transitions.", "time": "O(n)", "space": "O(1)",
             "code": """def jump(nums):
    jumps = end = furthest = 0
    for i in range(len(nums) - 1):
        furthest = max(furthest, i + nums[i])
        if i == end:
            jumps += 1
            end = furthest
    return jumps"""},
        ],
        "key_insight": "BFS levels can be windows over an array — no queue needed.",
        "edge_cases": ["Already at the end"],
    },
    {
        "id": "GRD-004", "title": "Gas Station Circuit", "difficulty": "Medium",
        "pattern": "Greedy", "data_structure": "Array",
        "prerequisites": ["Prefix Sum"], "minutes": 25,
        "outcome": "Prove that a failed start lets you skip every station in between.",
        "source": "Classic (LeetCode 134)",
        "description": "Station i has gas[i]; driving to i+1 costs cost[i]. Return the start index from which you can "
                       "complete the circuit once, or -1. The answer is unique if it exists.",
        "io": "Input: gas, cost (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["If total gas < total cost, impossible.",
                  "If you run dry going from s to i, no station between s and i can be a valid start either."],
        "function": "can_complete_circuit",
        "signature": "def can_complete_circuit(gas: list[int], cost: list[int]) -> int:",
        "tests": [[[[1, 2, 3, 4, 5], [3, 4, 5, 1, 2]], 3], [[[2, 3, 4], [3, 4, 3]], -1], [[[5], [4]], 0]],
        "approaches": [
            {"name": "Simulate from every start", "idea": "O(n) per start.", "time": "O(n²)", "space": "O(1)"},
            {"name": "One-pass greedy", "idea": "Reset start after a deficit.", "time": "O(n)", "space": "O(1)",
             "code": """def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    start = tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start"""},
        ],
        "comparison": "Any intermediate station k between s and i arrived with tank >= 0 from s — starting at k with an "
                      "empty tank is no better, so it also fails before i+1.",
        "key_insight": "Failure of a candidate can eliminate a whole range of candidates.",
        "edge_cases": ["Single station"],
    },
    {
        "id": "GRD-005", "title": "Partition Labels", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Intervals", "Hashing"], "data_structure": "HashMap",
        "prerequisites": ["HashMap"], "minutes": 20,
        "outcome": "Extend the current part to the last occurrence of every letter inside it.",
        "source": "Classic (LeetCode 763)",
        "description": "Split `s` into as many parts as possible so each letter appears in at most one part. Return the part sizes.",
        "io": "Input: s (str). Output: list[int].",
        "constraints": "1 <= len(s) <= 500",
        "hints": ["Record each letter's last index.", "The current part must extend to max(last[c]) of letters seen in it."],
        "function": "partition_labels",
        "signature": "def partition_labels(s: str) -> list[int]:",
        "tests": [[["ababcbacadefegdehijhklij"], [9, 7, 8]], [["eccbbbbdec"], [10]], [["abc"], [1, 1, 1]]],
        "approaches": [
            {"name": "Last-occurrence greedy", "idea": "Close the part when i == end.", "time": "O(n)", "space": "O(26)",
             "code": """def partition_labels(s):
    last = {ch: i for i, ch in enumerate(s)}
    out, start, end = [], 0, 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            out.append(end - start + 1)
            start = i + 1
    return out"""},
        ],
        "key_insight": "Each letter defines an interval [first, last]; merge overlapping intervals.",
        "edge_cases": ["All distinct letters", "One part"],
    },
    {
        "id": "GRD-006", "title": "Minimum Arrows to Burst Balloons", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Intervals", "Sorting"], "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 20,
        "outcome": "Sort intervals by end; shoot at the earliest end to cover the most.",
        "source": "Classic (LeetCode 452)",
        "description": "Balloons span [x_start, x_end] on the x-axis. An arrow at x bursts all balloons with "
                       "start <= x <= end. Return the minimum number of arrows to burst all balloons.",
        "io": "Input: points (list of [start, end]). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["Shoot at the end of the balloon that ends first. Which balloons does that also burst?"],
        "function": "find_min_arrow_shots",
        "signature": "def find_min_arrow_shots(points: list[list[int]]) -> int:",
        "tests": [[[[[10, 16], [2, 8], [1, 6], [7, 12]]], 2], [[[[1, 2], [3, 4], [5, 6], [7, 8]]], 4], [[[[1, 2], [2, 3], [3, 4], [4, 5]]], 2]],
        "approaches": [
            {"name": "Sort by end", "idea": "New arrow only when a balloon starts after the last arrow.", "time": "O(n log n)", "space": "O(1)",
             "code": """def find_min_arrow_shots(points):
    points.sort(key=lambda p: p[1])
    arrows = 0
    last = float('-inf')
    for start, end in points:
        if start > last:
            arrows += 1
            last = end
    return arrows"""},
        ],
        "comparison": "Sorting by END is the classic interval-scheduling greedy: the earliest-ending interval leaves the "
                      "most room. Sorting by start does not give this guarantee directly.",
        "key_insight": "Earliest end first — the interval scheduling greedy.",
        "edge_cases": ["Touching intervals share an arrow"],
    },
    {
        "id": "GRD-007", "title": "Lemonade Change", "difficulty": "Easy",
        "pattern": "Greedy", "also": ["Brute Force / Simulation"], "data_structure": "Counters",
        "prerequisites": ["None"], "minutes": 10,
        "outcome": "Prefer the change option that preserves flexibility.",
        "source": "Classic (LeetCode 860)",
        "description": "Lemonade costs $5. Customers pay with $5, $10 or $20 bills in order; you start with no change. "
                       "Return True if you can give correct change to everyone.",
        "io": "Input: bills (list[int]). Output: bool.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["For $20, prefer giving $10 + $5 over three $5s. Why?"],
        "function": "lemonade_change",
        "signature": "def lemonade_change(bills: list[int]) -> bool:",
        "tests": [[[[5, 5, 5, 10, 20]], True], [[[5, 5, 10, 10, 20]], False], [[[10]], False]],
        "approaches": [
            {"name": "Greedy counters", "idea": "Keep $5 bills — they're more versatile.", "time": "O(n)", "space": "O(1)",
             "code": """def lemonade_change(bills):
    fives = tens = 0
    for b in bills:
        if b == 5:
            fives += 1
        elif b == 10:
            if not fives:
                return False
            fives -= 1
            tens += 1
        else:
            if tens and fives:
                tens -= 1
                fives -= 1
            elif fives >= 3:
                fives -= 3
            else:
                return False
    return True"""},
        ],
        "key_insight": "Spend the less flexible resource first.",
        "edge_cases": ["First customer pays $10"],
    },
    {
        "id": "GRD-008", "title": "Candy Distribution", "difficulty": "Hard",
        "pattern": "Greedy", "data_structure": "Array",
        "prerequisites": ["Prefix Sum"], "minutes": 30,
        "outcome": "Satisfy left and right neighbour constraints with two separate passes.",
        "source": "Classic (LeetCode 135)",
        "description": "Children in a line have `ratings`. Each child gets at least one candy, and a child with a higher "
                       "rating than a neighbour gets more candies than that neighbour. Return the minimum total candies.",
        "io": "Input: ratings (list[int]). Output: int.",
        "constraints": "1 <= n <= 2·10^4",
        "hints": ["Handle 'greater than left neighbour' in a left-to-right pass.",
                  "Handle 'greater than right neighbour' in a right-to-left pass, taking the max."],
        "function": "candy",
        "signature": "def candy(ratings: list[int]) -> int:",
        "tests": [[[[1, 0, 2]], 5], [[[1, 2, 2]], 4], [[[1, 3, 2, 2, 1]], 7], [[[5]], 1]],
        "approaches": [
            {"name": "Two passes", "idea": "Each pass enforces one side.", "time": "O(n)", "space": "O(n)",
             "code": """def candy(ratings):
    n = len(ratings)
    c = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            c[i] = c[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            c[i] = max(c[i], c[i + 1] + 1)
    return sum(c)"""},
        ],
        "key_insight": "Split two-sided constraints into two one-sided passes.",
        "edge_cases": ["Equal neighbours have no constraint"],
    },
    {
        "id": "GRD-009", "title": "Hand of Straights", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Frequency Counting", "Sorting"], "data_structure": "HashMap",
        "prerequisites": ["Counter", "Sorting"], "minutes": 20,
        "outcome": "Start groups at the smallest available card — it can only be a group start.",
        "source": "Classic (LeetCode 846)",
        "description": "Return True if `hand` can be rearranged into groups of `group_size` consecutive cards.",
        "io": "Input: hand (list[int]), group_size (int). Output: bool.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["The smallest remaining card must start a group."],
        "function": "is_n_straight_hand",
        "signature": "def is_n_straight_hand(hand: list[int], group_size: int) -> bool:",
        "tests": [[[[1, 2, 3, 6, 2, 3, 4, 7, 8], 3], True], [[[1, 2, 3, 4, 5], 4], False], [[[1, 1, 2, 2, 3, 3], 3], True]],
        "approaches": [
            {"name": "Counter + sorted keys", "idea": "Consume groups starting at the smallest card.", "time": "O(n log n)", "space": "O(n)",
             "code": """from collections import Counter

def is_n_straight_hand(hand, group_size):
    if len(hand) % group_size:
        return False
    count = Counter(hand)
    for card in sorted(count):
        need = count[card]
        if need:
            for c in range(card, card + group_size):
                if count[c] < need:
                    return False
                count[c] -= need
    return True"""},
        ],
        "key_insight": "Find an element whose role is forced, act on it, repeat.",
        "edge_cases": ["Length not divisible by group size"],
    },
    {
        "id": "GRD-010", "title": "Valid Parenthesis String With Wildcards", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Stack", "2D DP"], "data_structure": "Counters",
        "prerequisites": ["STK-001"], "minutes": 25,
        "outcome": "Track a RANGE of possible open counts instead of one value.",
        "source": "Classic (LeetCode 678)",
        "description": "`s` contains '(', ')' and '*', where '*' can be '(', ')' or empty. Return True if it can be valid.",
        "io": "Input: s (str). Output: bool.",
        "constraints": "1 <= len(s) <= 100",
        "hints": ["Keep lo/hi = minimum/maximum possible number of unmatched '('.",
                  "If hi < 0 → invalid. Clamp lo at 0. Valid if lo == 0 at the end."],
        "function": "check_valid_string",
        "signature": "def check_valid_string(s: str) -> bool:",
        "tests": [[["()"], True], [["(*)"], True], [["(*))"], True], [["(("], False], [["*)("], False]],
        "approaches": [
            {"name": "DP over (index, open count)", "idea": "Track all reachable counts.", "time": "O(n²)", "space": "O(n²)"},
            {"name": "Greedy range of opens", "idea": "lo/hi bounds.", "time": "O(n)", "space": "O(1)",
             "code": """def check_valid_string(s):
    lo = hi = 0
    for ch in s:
        if ch == '(':
            lo += 1
            hi += 1
        elif ch == ')':
            lo -= 1
            hi -= 1
        else:
            lo -= 1
            hi += 1
        if hi < 0:
            return False
        lo = max(lo, 0)
    return lo == 0"""},
        ],
        "comparison": "The DP's set of reachable counts is always a contiguous range, so two numbers describe it.",
        "key_insight": "When a set of states is always an interval, track its endpoints.",
        "edge_cases": ["Stars only", "Unmatched ')' early"],
    },
    {
        "id": "GRD-011", "title": "Two City Scheduling", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Sorting"], "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 20,
        "outcome": "Sort by relative cost difference to decide assignments.",
        "source": "Classic (LeetCode 1029)",
        "description": "2n people; costs[i] = [a_cost, b_cost]. Send exactly n people to city A and n to city B with minimum total cost.",
        "io": "Input: costs (list of [a, b]). Output: int.",
        "constraints": "2 <= 2n <= 100",
        "hints": ["Imagine sending everyone to B, then choose n people to switch to A. Who saves the most?"],
        "function": "two_city_sched_cost",
        "signature": "def two_city_sched_cost(costs: list[list[int]]) -> int:",
        "tests": [[[[[10, 20], [30, 200], [400, 50], [30, 20]]], 110], [[[[259, 770], [448, 54], [926, 667], [184, 139], [840, 118], [577, 469]]], 1859]],
        "approaches": [
            {"name": "Sort by a - b", "idea": "First half to A, rest to B.", "time": "O(n log n)", "space": "O(1)",
             "code": """def two_city_sched_cost(costs):
    costs.sort(key=lambda c: c[0] - c[1])
    n = len(costs) // 2
    return sum(c[0] for c in costs[:n]) + sum(c[1] for c in costs[n:])"""},
        ],
        "key_insight": "Decide by marginal difference, not absolute cost.",
        "edge_cases": ["Ties in difference"],
    },
    {
        "id": "GRD-012", "title": "Maximum Units on a Truck", "difficulty": "Easy",
        "pattern": "Greedy", "also": ["Sorting"], "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 10,
        "outcome": "Fractional-knapsack-style greedy when items are divisible by count.",
        "source": "Classic (LeetCode 1710)",
        "description": "box_types[i] = [number_of_boxes, units_per_box]. A truck carries at most `truck_size` boxes. "
                       "Return the maximum total units.",
        "io": "Input: box_types, truck_size. Output: int.",
        "constraints": "1 <= len(box_types) <= 1000",
        "hints": ["Take boxes with the most units per box first."],
        "function": "maximum_units",
        "signature": "def maximum_units(box_types: list[list[int]], truck_size: int) -> int:",
        "tests": [[[[[1, 3], [2, 2], [3, 1]], 4], 8], [[[[5, 10], [2, 5], [4, 7], [3, 9]], 10], 91]],
        "approaches": [
            {"name": "Sort by units desc", "idea": "Fill greedily.", "time": "O(n log n)", "space": "O(1)",
             "code": """def maximum_units(box_types, truck_size):
    total = 0
    for count, units in sorted(box_types, key=lambda b: -b[1]):
        take = min(count, truck_size)
        total += take * units
        truck_size -= take
        if truck_size == 0:
            break
    return total"""},
        ],
        "comparison": "Greedy works because every box takes the same space (weight 1). With different weights and "
                      "indivisible items this becomes 0/1 knapsack, which needs DP.",
        "key_insight": "Know when greedy breaks: unequal weights + indivisible items → DP.",
        "edge_cases": ["Truck larger than all boxes"],
    },
]
