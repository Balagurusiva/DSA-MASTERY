"""Stacks: matching/nesting, expression evaluation, monotonic stacks, design."""

PROBLEMS = [
    {
        "id": "STK-001", "title": "Valid Parentheses", "difficulty": "Easy",
        "pattern": "Stack", "data_structure": "Stack",
        "prerequisites": ["Stack"], "minutes": 10,
        "outcome": "Use a stack for most-recent-unmatched (LIFO) matching.",
        "source": "Classic (LeetCode 20)",
        "description": "Given a string of '()[]{}', return True if every opening bracket is closed by the same type in "
                       "the correct order.",
        "io": "Input: s (str). Output: bool.",
        "constraints": "1 <= len(s) <= 10^4",
        "hints": ["The most recent unclosed bracket must be closed first — LIFO."],
        "function": "is_valid",
        "signature": "def is_valid(s: str) -> bool:",
        "tests": [[["()"], True], [["()[]{}"], True], [["(]"], False], [["([)]"], False], [["{[]}"], True], [["(("], False], [[")"], False]],
        "approaches": [
            {"name": "Repeated replace", "idea": "Remove '()', '[]', '{}' until stable.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Stack", "idea": "Push openers; each closer must match the top.", "time": "O(n)", "space": "O(n)",
             "code": """def is_valid(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack"""},
        ],
        "key_insight": "Nesting = LIFO = stack.",
        "edge_cases": ["Starts with a closer", "Unclosed openers at the end"],
    },
    {
        "id": "STK-002", "title": "Min Stack", "difficulty": "Medium",
        "pattern": "Design", "also": ["Stack"], "data_structure": "Stack",
        "prerequisites": ["Stack"], "minutes": 15, "kind": "design",
        "outcome": "Store auxiliary state per element so queries stay O(1) after pops.",
        "source": "Classic (LeetCode 155)",
        "description": "Design a stack supporting push(val), pop(), top() and get_min() — all in O(1).",
        "io": "Class MinStack with methods push(val) -> None, pop() -> None, top() -> int, get_min() -> int.",
        "constraints": "pop/top/get_min are only called on non-empty stacks; up to 3·10^4 calls",
        "hints": ["When you pop, the minimum might change. What if each entry remembered the minimum at its time?"],
        "function": "MinStack",
        "signature": "class MinStack:\n    def __init__(self):\n    def push(self, val: int) -> None:\n    def pop(self) -> None:\n    def top(self) -> int:\n    def get_min(self) -> int:",
        "tests": [
            [["MinStack", "push", "push", "push", "get_min", "pop", "top", "get_min"],
             [[], [-2], [0], [-3], [], [], [], []], [None, None, None, None, -3, None, 0, -2]],
        ],
        "approaches": [
            {"name": "Pairs (value, min so far)", "idea": "Each stack entry carries the min beneath it.", "time": "O(1) per op", "space": "O(n)",
             "code": """class MinStack:
    def __init__(self):
        self.stack = []

    def push(self, val):
        current_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, current_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def get_min(self):
        return self.stack[-1][1]"""},
        ],
        "key_insight": "A stack's history is its own undo log — store snapshots of derived state.",
        "edge_cases": ["Duplicate minimums"],
    },
    {
        "id": "STK-003", "title": "Evaluate Reverse Polish Notation", "difficulty": "Medium",
        "pattern": "Stack", "data_structure": "Stack",
        "prerequisites": ["STK-001"], "minutes": 15,
        "outcome": "Evaluate postfix expressions with an operand stack.",
        "source": "Classic (LeetCode 150)",
        "description": "Evaluate an expression in Reverse Polish Notation given as `tokens`. Operators are + - * /. "
                       "Division truncates toward zero.",
        "io": "Input: tokens (list[str]). Output: int.",
        "constraints": "1 <= len(tokens) <= 10^4; always valid",
        "hints": ["Push numbers. An operator pops two operands — careful with order (a op b where b was on top).",
                  "Truncation toward zero: int(a / b), not a // b."],
        "function": "eval_rpn",
        "signature": "def eval_rpn(tokens: list[str]) -> int:",
        "tests": [[[["2", "1", "+", "3", "*"]], 9], [[["4", "13", "5", "/", "+"]], 6], [[["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]], 22]],
        "approaches": [
            {"name": "Operand stack", "idea": "Pop two, apply, push result.", "time": "O(n)", "space": "O(n)",
             "code": """def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t in '+-*/' and len(t) == 1:
            b, a = stack.pop(), stack.pop()
            if t == '+':
                stack.append(a + b)
            elif t == '-':
                stack.append(a - b)
            elif t == '*':
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(t))
    return stack[0]"""},
        ],
        "key_insight": "Postfix removes the need for precedence — a stack is the evaluator.",
        "edge_cases": ["Negative numbers like '-11'", "Negative division"],
    },
    {
        "id": "STK-004", "title": "Daily Temperatures", "difficulty": "Medium",
        "pattern": "Monotonic Stack", "data_structure": "Stack",
        "prerequisites": ["Stack"], "minutes": 20,
        "outcome": "Learn the core monotonic stack: unresolved indices waiting for a larger value.",
        "source": "Classic (LeetCode 739)",
        "description": "For each day in `temperatures`, return how many days until a warmer temperature, or 0 if none.",
        "io": "Input: temperatures (list[int]). Output: list[int].",
        "constraints": "1 <= n <= 10^5",
        "hints": [
            "Brute force scans right for every day — O(n²).",
            "Keep a stack of days still waiting for a warmer day; temperatures on it are decreasing.",
            "When today is warmer than the top, today is the answer for that day — pop it.",
        ],
        "function": "daily_temperatures",
        "signature": "def daily_temperatures(temperatures: list[int]) -> list[int]:",
        "tests": [[[[73, 74, 75, 71, 69, 72, 76, 73]], [1, 1, 4, 2, 1, 1, 0, 0]], [[[30, 40, 50, 60]], [1, 1, 1, 0]], [[[30, 60, 90]], [1, 1, 0]], [[[50, 40]], [0, 0]]],
        "approaches": [
            {"name": "Scan right for each day", "idea": "Nested loop.", "time": "O(n²)", "space": "O(1)",
             "code": """def daily_temperatures(temperatures):
    n = len(temperatures)
    ans = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if temperatures[j] > temperatures[i]:
                ans[i] = j - i
                break
    return ans"""},
            {"name": "Monotonic decreasing stack", "idea": "Pop while today is warmer.", "time": "O(n)", "space": "O(n)",
             "code": """def daily_temperatures(temperatures):
    ans = [0] * len(temperatures)
    stack = []  # indices with decreasing temperatures
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            j = stack.pop()
            ans[j] = i - j
        stack.append(i)
    return ans"""},
        ],
        "comparison": "Each index is pushed and popped at most once → O(n) despite the nested while. The stack holds "
                      "exactly the days whose answer is still unknown; it stays decreasing because a warmer day "
                      "would have resolved the cooler ones.",
        "key_insight": "'Next greater/smaller element' → monotonic stack of unresolved indices.",
        "edge_cases": ["Strictly decreasing temperatures", "Equal temperatures (not warmer)"],
    },
    {
        "id": "STK-005", "title": "Next Greater Element Lookup", "difficulty": "Easy",
        "pattern": "Monotonic Stack", "also": ["Hashing"], "data_structure": "Stack",
        "prerequisites": ["STK-004"], "minutes": 15,
        "outcome": "Pre-compute next-greater for all values once, then answer queries via a dict.",
        "source": "Classic (LeetCode 496)",
        "description": "`nums1` is a subset of `nums2` (distinct values). For each x in nums1, find the first greater "
                       "element to the right of x in nums2, or -1.",
        "io": "Input: nums1, nums2 (list[int]). Output: list[int].",
        "constraints": "1 <= len(nums1) <= len(nums2) <= 1000",
        "hints": ["Compute next-greater for every value of nums2 with a monotonic stack; store in a dict."],
        "function": "next_greater_element",
        "signature": "def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:",
        "tests": [[[[4, 1, 2], [1, 3, 4, 2]], [-1, 3, -1]], [[[2, 4], [1, 2, 3, 4]], [3, -1]]],
        "approaches": [
            {"name": "Monotonic stack + dict", "idea": "One pass over nums2.", "time": "O(n + m)", "space": "O(m)",
             "code": """def next_greater_element(nums1, nums2):
    nxt, stack = {}, []
    for x in nums2:
        while stack and stack[-1] < x:
            nxt[stack.pop()] = x
        stack.append(x)
    return [nxt.get(x, -1) for x in nums1]"""},
        ],
        "key_insight": "Pre-compute for all, query cheaply.",
        "edge_cases": ["No greater element"],
    },
    {
        "id": "STK-006", "title": "Next Greater Element in Circular Array", "difficulty": "Medium",
        "pattern": "Monotonic Stack", "data_structure": "Stack",
        "prerequisites": ["STK-004"], "minutes": 20,
        "outcome": "Handle wrap-around by iterating twice with index % n.",
        "source": "Classic (LeetCode 503)",
        "description": "For each element of circular array `nums`, return the next greater number traversing forward "
                       "(wrapping around), or -1.",
        "io": "Input: nums (list[int]). Output: list[int].",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Simulate the circle by looping 2n times and using i % n."],
        "function": "next_greater_circular",
        "signature": "def next_greater_circular(nums: list[int]) -> list[int]:",
        "tests": [[[[1, 2, 1]], [2, -1, 2]], [[[1, 2, 3, 4, 3]], [2, 3, 4, -1, 4]], [[[5]], [-1]]],
        "approaches": [
            {"name": "Two passes with a stack", "idea": "Second pass only resolves, doesn't push.", "time": "O(n)", "space": "O(n)",
             "code": """def next_greater_circular(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(2 * n):
        x = nums[i % n]
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x
        if i < n:
            stack.append(i)
    return ans"""},
        ],
        "key_insight": "Circular arrays: conceptually concatenate the array with itself.",
        "edge_cases": ["Maximum element has -1", "All equal"],
    },
    {
        "id": "STK-007", "title": "Largest Rectangle in Histogram", "difficulty": "Hard",
        "pattern": "Monotonic Stack", "data_structure": "Stack",
        "prerequisites": ["STK-004"], "minutes": 40,
        "outcome": "Find, for each bar, how far it extends left and right using a monotonic increasing stack.",
        "source": "Classic (LeetCode 84)",
        "description": "Given bar heights of width 1, return the area of the largest rectangle in the histogram.",
        "io": "Input: heights (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": [
            "If bar i is the shortest bar of the rectangle, the rectangle extends until a shorter bar on each side.",
            "Keep an increasing stack. When a shorter bar arrives, the popped bar's right limit is i, its left limit is the new top.",
            "Append a 0-height sentinel to flush the stack.",
        ],
        "function": "largest_rectangle_area",
        "signature": "def largest_rectangle_area(heights: list[int]) -> int:",
        "tests": [[[[2, 1, 5, 6, 2, 3]], 10], [[[2, 4]], 4], [[[1]], 1], [[[6, 2, 5, 4, 5, 1, 6]], 12]],
        "approaches": [
            {"name": "Expand from each bar", "idea": "Walk left/right while bars are >= current.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Monotonic increasing stack", "idea": "Pop computes area for the popped bar.", "time": "O(n)", "space": "O(n)",
             "code": """def largest_rectangle_area(heights):
    stack = []  # indices, increasing heights
    best = 0
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            left = stack[-1] + 1 if stack else 0
            best = max(best, height * (i - left))
        stack.append(i)
    return best"""},
        ],
        "comparison": "Brute force searches boundaries per bar. The stack finds 'previous smaller' and 'next smaller' "
                      "for every bar in one pass: the bar below in the stack is the previous smaller, the bar causing "
                      "the pop is the next smaller.",
        "key_insight": "Fix the limiting element (the minimum) and find its maximal extent.",
        "edge_cases": ["Increasing heights (sentinel needed)", "Equal heights"],
    },
    {
        "id": "STK-008", "title": "Decode Nested String", "difficulty": "Medium",
        "pattern": "Stack", "also": ["Recursion"], "data_structure": "Stack",
        "prerequisites": ["STK-001"], "minutes": 25,
        "outcome": "Save and restore context (current string, multiplier) on a stack for nested structures.",
        "source": "Classic (LeetCode 394 - Decode String)",
        "description": "Decode strings encoded as k[encoded], meaning the encoded part repeated k times; nesting is "
                       "allowed. Example: '3[a2[c]]' -> 'accaccacc'.",
        "io": "Input: s (str). Output: str.",
        "constraints": "1 <= len(s) <= 30; k <= 300; valid input",
        "hints": ["On '[': push (current_string, k) and start fresh.", "On ']': pop and set current = prev + k * current."],
        "function": "decode_string",
        "signature": "def decode_string(s: str) -> str:",
        "tests": [[["3[a]2[bc]"], "aaabcbc"], [["3[a2[c]]"], "accaccacc"], [["2[abc]3[cd]ef"], "abcabccdcdcdef"], [["10[a]"], "aaaaaaaaaa"]],
        "approaches": [
            {"name": "Stack of contexts", "idea": "Push context at '[', combine at ']'.", "time": "O(output)", "space": "O(output)",
             "code": """def decode_string(s):
    stack = []
    cur, k = "", 0
    for ch in s:
        if ch.isdigit():
            k = k * 10 + int(ch)
        elif ch == '[':
            stack.append((cur, k))
            cur, k = "", 0
        elif ch == ']':
            prev, times = stack.pop()
            cur = prev + cur * times
        else:
            cur += ch
    return cur"""},
            {"name": "Recursive descent", "idea": "A function parses until its matching ']'.", "time": "O(output)", "space": "O(depth)"},
        ],
        "key_insight": "Nested structure → stack (explicit) or recursion (implicit stack).",
        "edge_cases": ["Multi-digit k", "Letters after brackets"],
    },
    {
        "id": "STK-009", "title": "Asteroid Collision", "difficulty": "Medium",
        "pattern": "Stack", "data_structure": "Stack",
        "prerequisites": ["STK-001"], "minutes": 20,
        "outcome": "Simulate interactions where a new item may destroy several previous items.",
        "source": "Classic (LeetCode 735)",
        "description": "Asteroids move in a row: positive moves right, negative moves left, absolute value is size. "
                       "When two meet, the smaller explodes; equal sizes both explode. Return the final state.",
        "io": "Input: asteroids (list[int]). Output: list[int].",
        "constraints": "2 <= n <= 10^4; no zeros",
        "hints": ["Only a right-moving asteroid on the stack can collide with a new left-moving one."],
        "function": "asteroid_collision",
        "signature": "def asteroid_collision(asteroids: list[int]) -> list[int]:",
        "tests": [[[[5, 10, -5]], [5, 10]], [[[8, -8]], []], [[[10, 2, -5]], [10]], [[[-2, -1, 1, 2]], [-2, -1, 1, 2]]],
        "approaches": [
            {"name": "Stack simulation", "idea": "Resolve collisions against the top.", "time": "O(n)", "space": "O(n)",
             "code": """def asteroid_collision(asteroids):
    stack = []
    for a in asteroids:
        alive = True
        while alive and a < 0 and stack and stack[-1] > 0:
            if stack[-1] < -a:
                stack.pop()
            elif stack[-1] == -a:
                stack.pop()
                alive = False
            else:
                alive = False
        if alive:
            stack.append(a)
    return stack"""},
        ],
        "key_insight": "The stack holds the stable survivors so far.",
        "edge_cases": ["Left-movers at the start never collide"],
    },
    {
        "id": "STK-010", "title": "Remove K Digits", "difficulty": "Medium",
        "pattern": "Monotonic Stack", "also": ["Greedy"], "data_structure": "Stack",
        "prerequisites": ["STK-004"], "minutes": 25,
        "outcome": "Greedy + monotonic stack: remove a digit when a smaller digit follows it.",
        "source": "Classic (LeetCode 402)",
        "description": "Remove `k` digits from the number string `num` to make the smallest possible number. Return it "
                       "without leading zeros ('0' if empty).",
        "io": "Input: num (str), k (int). Output: str.",
        "constraints": "1 <= k <= len(num) <= 10^5",
        "hints": ["Leftmost digits matter most. If a digit is larger than the next, removing it helps."],
        "function": "remove_kdigits",
        "signature": "def remove_kdigits(num: str, k: int) -> str:",
        "tests": [[["1432219", 3], "1219"], [["10200", 1], "200"], [["10", 2], "0"], [["112", 1], "11"]],
        "approaches": [
            {"name": "Monotonic increasing stack", "idea": "Pop larger digits while k > 0.", "time": "O(n)", "space": "O(n)",
             "code": """def remove_kdigits(num, k):
    stack = []
    for d in num:
        while k and stack and stack[-1] > d:
            stack.pop()
            k -= 1
        stack.append(d)
    if k:
        stack = stack[:-k]
    return ''.join(stack).lstrip('0') or '0'"""},
        ],
        "key_insight": "Lexicographically smallest after deletions → increasing stack.",
        "edge_cases": ["Leading zeros", "Remove all digits", "Non-decreasing input (remove from end)"],
    },
    {
        "id": "STK-011", "title": "Simplify Unix Path", "difficulty": "Medium",
        "pattern": "Stack", "data_structure": "Stack",
        "prerequisites": ["Stack"], "minutes": 15,
        "outcome": "Use a stack of directory names to process '..' and '.'.",
        "source": "Classic (LeetCode 71)",
        "description": "Simplify an absolute Unix-style path: '.' means current dir, '..' means parent, multiple "
                       "slashes count as one. Return the canonical path.",
        "io": "Input: path (str). Output: str.",
        "constraints": "1 <= len(path) <= 3000",
        "hints": ["Split by '/', ignore '' and '.', pop on '..'."],
        "function": "simplify_path",
        "signature": "def simplify_path(path: str) -> str:",
        "tests": [[["/home/"], "/home"], [["/../"], "/"], [["/home//foo/"], "/home/foo"], [["/a/./b/../../c/"], "/c"]],
        "approaches": [
            {"name": "Stack of parts", "idea": "Push names, pop on '..'.", "time": "O(n)", "space": "O(n)",
             "code": """def simplify_path(path):
    stack = []
    for part in path.split('/'):
        if part == '..':
            if stack:
                stack.pop()
        elif part and part != '.':
            stack.append(part)
    return '/' + '/'.join(stack)"""},
        ],
        "key_insight": "'Go back' operations → stack.",
        "edge_cases": ["'..' at root", "Names like '...'"],
    },
    {
        "id": "STK-012", "title": "Basic Calculator With Precedence", "difficulty": "Medium",
        "pattern": "Stack", "data_structure": "Stack",
        "prerequisites": ["STK-003"], "minutes": 25,
        "outcome": "Handle operator precedence by resolving * and / immediately and deferring + and -.",
        "source": "Classic (LeetCode 227 - Basic Calculator II)",
        "description": "Evaluate an expression string containing non-negative integers, '+', '-', '*', '/' and spaces "
                       "(no parentheses). Division truncates toward zero.",
        "io": "Input: s (str). Output: int.",
        "constraints": "1 <= len(s) <= 3·10^5; valid expression",
        "hints": ["Push signed terms for + and -; for * and / combine with the stack top immediately.",
                  "Process the previous operator when you finish reading a number."],
        "function": "calculate",
        "signature": "def calculate(s: str) -> int:",
        "tests": [[["3+2*2"], 7], [[" 3/2 "], 1], [[" 3+5 / 2 "], 5], [["14-3/2"], 13]],
        "approaches": [
            {"name": "Stack of terms", "idea": "Sum of the stack at the end.", "time": "O(n)", "space": "O(n)",
             "code": """def calculate(s):
    stack, num, op = [], 0, '+'
    for i, ch in enumerate(s):
        if ch.isdigit():
            num = num * 10 + int(ch)
        if (not ch.isdigit() and ch != ' ') or i == len(s) - 1:
            if op == '+':
                stack.append(num)
            elif op == '-':
                stack.append(-num)
            elif op == '*':
                stack.append(stack.pop() * num)
            else:
                stack.append(int(stack.pop() / num))
            op, num = ch, 0
    return sum(stack)"""},
        ],
        "key_insight": "Higher precedence → resolve now; lower precedence → defer onto the stack.",
        "edge_cases": ["Spaces", "Trailing number", "Negative intermediate division"],
    },
    {
        "id": "STK-013", "title": "Online Stock Span", "difficulty": "Medium",
        "pattern": "Monotonic Stack", "also": ["Design"], "data_structure": "Stack",
        "prerequisites": ["STK-004"], "minutes": 20, "kind": "design",
        "outcome": "Apply a monotonic stack in a streaming (online) setting, compressing popped spans.",
        "source": "Classic (LeetCode 901)",
        "description": "Design StockSpanner: next(price) returns the span — the number of consecutive days up to and "
                       "including today with price <= today's price.",
        "io": "Class StockSpanner with next(price) -> int.",
        "constraints": "up to 10^4 calls",
        "hints": ["Store (price, span) pairs; when popping smaller-or-equal prices, absorb their spans."],
        "function": "StockSpanner",
        "signature": "class StockSpanner:\n    def __init__(self):\n    def next(self, price: int) -> int:",
        "tests": [[["StockSpanner", "next", "next", "next", "next", "next", "next", "next"],
                   [[], [100], [80], [60], [70], [60], [75], [85]], [None, 1, 1, 1, 2, 1, 4, 6]]],
        "approaches": [
            {"name": "Monotonic stack of (price, span)", "idea": "Merge spans of popped days.", "time": "O(1) amortised", "space": "O(n)",
             "code": """class StockSpanner:
    def __init__(self):
        self.stack = []

    def next(self, price):
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span"""},
        ],
        "key_insight": "Popped elements can be summarised by the element that popped them.",
        "edge_cases": ["Equal prices count toward the span"],
    },
    {
        "id": "STK-014", "title": "Sum of Subarray Minimums", "difficulty": "Medium",
        "pattern": "Monotonic Stack", "data_structure": "Stack",
        "prerequisites": ["STK-007"], "minutes": 35,
        "outcome": "Count contributions: each element is the minimum of (left span × right span) subarrays.",
        "source": "Classic (LeetCode 907)",
        "description": "Return the sum of min(sub) over every contiguous subarray of `arr`, modulo 10^9 + 7.",
        "io": "Input: arr (list[int]). Output: int.",
        "constraints": "1 <= n <= 3·10^4",
        "hints": [
            "Instead of enumerating subarrays, ask: for how many subarrays is arr[i] the minimum?",
            "Count choices of left end and right end: distances to previous smaller and next smaller-or-equal.",
        ],
        "function": "sum_subarray_mins",
        "signature": "def sum_subarray_mins(arr: list[int]) -> int:",
        "tests": [[[[3, 1, 2, 4]], 17], [[[11, 81, 94, 43, 3]], 444], [[[1, 1]], 3]],
        "approaches": [
            {"name": "All subarrays with running min", "idea": "O(n²) pairs.", "time": "O(n²)", "space": "O(1)",
             "code": """def sum_subarray_mins(arr):
    total = 0
    for i in range(len(arr)):
        m = arr[i]
        for j in range(i, len(arr)):
            m = min(m, arr[j])
            total += m
    return total % (10**9 + 7)"""},
            {"name": "Contribution with monotonic stack", "idea": "arr[i] × left[i] × right[i].", "time": "O(n)", "space": "O(n)",
             "code": """def sum_subarray_mins(arr):
    n = len(arr)
    left, right = [0] * n, [0] * n
    stack = []
    for i in range(n):                       # previous strictly smaller
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        left[i] = i - (stack[-1] if stack else -1)
        stack.append(i)
    stack = []
    for i in range(n - 1, -1, -1):           # next smaller (ties go right)
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()
        right[i] = (stack[-1] if stack else n) - i
        stack.append(i)
    return sum(a * l * r for a, l, r in zip(arr, left, right)) % (10**9 + 7)"""},
        ],
        "comparison": "Contribution technique flips the loop: per element instead of per subarray. Strict vs "
                      "non-strict comparisons on each side avoid double counting equal values.",
        "key_insight": "Sum over subarrays of f = sum over elements of (value × number of subarrays where it decides f).",
        "edge_cases": ["Duplicate values (tie-breaking)"],
    },
]
