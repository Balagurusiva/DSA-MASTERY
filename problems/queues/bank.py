"""Queues & deques: FIFO simulation, design, monotonic deques for window extremes."""

PROBLEMS = [
    {
        "id": "QUE-001", "title": "Queue Using Two Stacks", "difficulty": "Easy",
        "pattern": "Design", "also": ["Stack"], "data_structure": "Stack",
        "prerequisites": ["Stack", "Queue"], "minutes": 15, "kind": "design",
        "outcome": "Understand amortised O(1) by moving elements between two stacks lazily.",
        "source": "Classic (LeetCode 232)",
        "description": "Implement a FIFO queue using only stack operations: push(x), pop(), peek(), empty().",
        "io": "Class MyQueue with push(x) -> None, pop() -> int, peek() -> int, empty() -> bool.",
        "constraints": "pop/peek only on non-empty queue",
        "hints": ["Use an 'in' stack and an 'out' stack. Refill 'out' only when it is empty."],
        "function": "MyQueue",
        "signature": "class MyQueue:\n    def __init__(self):\n    def push(self, x: int) -> None:\n    def pop(self) -> int:\n    def peek(self) -> int:\n    def empty(self) -> bool:",
        "tests": [[["MyQueue", "push", "push", "peek", "pop", "empty", "push", "pop", "pop", "empty"],
                   [[], [1], [2], [], [], [], [3], [], [], []], [None, None, None, 1, 1, False, None, 2, 3, True]]],
        "approaches": [
            {"name": "Two stacks (lazy transfer)", "idea": "Each element moves in→out once.", "time": "O(1) amortised", "space": "O(n)",
             "code": """class MyQueue:
    def __init__(self):
        self.inbox, self.outbox = [], []

    def push(self, x):
        self.inbox.append(x)

    def _shift(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self):
        self._shift()
        return self.outbox.pop()

    def peek(self):
        self._shift()
        return self.outbox[-1]

    def empty(self):
        return not self.inbox and not self.outbox"""},
        ],
        "key_insight": "Amortised analysis: an occasional O(n) step is fine if each element pays O(1) in total.",
        "edge_cases": ["Interleaved pushes and pops"],
    },
    {
        "id": "QUE-002", "title": "Recent Request Counter", "difficulty": "Easy",
        "pattern": "Queue / Deque", "also": ["Design"], "data_structure": "Deque",
        "prerequisites": ["Queue"], "minutes": 10, "kind": "design",
        "outcome": "Use a deque as a time-based sliding window.",
        "source": "Classic (LeetCode 933)",
        "description": "Design RecentCounter: ping(t) records a request at time t (strictly increasing) and returns the "
                       "number of requests in [t - 3000, t].",
        "io": "Class RecentCounter with ping(t) -> int.",
        "constraints": "up to 10^4 calls",
        "hints": ["Pop from the left while the oldest request is too old."],
        "function": "RecentCounter",
        "signature": "class RecentCounter:\n    def __init__(self):\n    def ping(self, t: int) -> int:",
        "tests": [[["RecentCounter", "ping", "ping", "ping", "ping"], [[], [1], [100], [3001], [3002]], [None, 1, 2, 3, 3]]],
        "approaches": [
            {"name": "Deque window", "idea": "Evict expired times from the front.", "time": "O(1) amortised", "space": "O(window)",
             "code": """from collections import deque

class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t):
        self.q.append(t)
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)"""},
        ],
        "key_insight": "Sorted arrivals + expiry → queue.",
        "edge_cases": ["Boundary t - 3000 is inclusive"],
    },
    {
        "id": "QUE-003", "title": "Sliding Window Maximum", "difficulty": "Hard",
        "pattern": "Monotonic Queue", "also": ["Sliding Window", "Heap / Top-K"], "data_structure": "Deque",
        "prerequisites": ["SLW-001", "STK-004"], "minutes": 35,
        "outcome": "Maintain a decreasing deque of indices to get each window's max in O(1).",
        "source": "Classic (LeetCode 239)",
        "description": "Return the maximum of each window of size `k` as it slides from left to right across `nums`.",
        "io": "Input: nums (list[int]), k (int). Output: list[int] of length n - k + 1.",
        "constraints": "1 <= k <= n <= 10^5",
        "hints": [
            "If a newer element is larger than an older one, the older one can NEVER be a maximum again.",
            "Keep a deque of indices with decreasing values; the front is the current max.",
            "Drop the front when it leaves the window.",
        ],
        "function": "max_sliding_window",
        "signature": "def max_sliding_window(nums: list[int], k: int) -> list[int]:",
        "tests": [[[[1, 3, -1, -3, 5, 3, 6, 7], 3], [3, 3, 5, 5, 6, 7]], [[[1], 1], [1]], [[[9, 8, 7, 6], 2], [9, 8, 7]], [[[1, -1], 1], [1, -1]]],
        "approaches": [
            {"name": "Max of each window", "idea": "max(nums[i:i+k]).", "time": "O(n·k)", "space": "O(1)",
             "code": """def max_sliding_window(nums, k):
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]"""},
            {"name": "Max-heap with lazy deletion", "idea": "Pop heap top while it's outside the window.", "time": "O(n log n)", "space": "O(n)"},
            {"name": "Monotonic deque", "idea": "Decreasing deque of indices.", "time": "O(n)", "space": "O(k)",
             "code": """from collections import deque

def max_sliding_window(nums, k):
    dq, out = deque(), []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()              # smaller older elements are useless
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()          # front left the window
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out"""},
        ],
        "comparison": "The heap keeps useless elements around. The deque discards any element dominated by a newer, "
                      "larger one — it is both older (leaves sooner) and smaller.",
        "key_insight": "Discard dominated candidates: older AND worse can never win.",
        "edge_cases": ["k = 1", "Decreasing input", "Duplicates"],
    },
    {
        "id": "QUE-004", "title": "Design Circular Queue", "difficulty": "Medium",
        "pattern": "Design", "also": ["Queue / Deque"], "data_structure": "Queue",
        "prerequisites": ["Queue", "Modular arithmetic"], "minutes": 20, "kind": "design",
        "outcome": "Implement a ring buffer with head index and size using modular arithmetic.",
        "source": "Classic (LeetCode 622)",
        "description": "Implement a fixed-capacity circular queue: en_queue(v) -> bool, de_queue() -> bool, "
                       "front() -> int (-1 if empty), rear() -> int (-1 if empty), is_empty(), is_full().",
        "io": "Class MyCircularQueue(k) with the methods above.",
        "constraints": "1 <= k <= 1000",
        "hints": ["Store head and count; tail index = (head + count - 1) % k."],
        "function": "MyCircularQueue",
        "signature": "class MyCircularQueue:\n    def __init__(self, k: int):\n    def en_queue(self, value: int) -> bool:\n    def de_queue(self) -> bool:\n    def front(self) -> int:\n    def rear(self) -> int:\n    def is_empty(self) -> bool:\n    def is_full(self) -> bool:",
        "tests": [[["MyCircularQueue", "en_queue", "en_queue", "en_queue", "en_queue", "rear", "is_full", "de_queue", "en_queue", "rear"],
                   [[3], [1], [2], [3], [4], [], [], [], [4], []], [None, True, True, True, False, 3, True, True, True, 4]]],
        "approaches": [
            {"name": "Array + head + count", "idea": "Indices wrap with modulo.", "time": "O(1) per op", "space": "O(k)",
             "code": """class MyCircularQueue:
    def __init__(self, k):
        self.buf = [0] * k
        self.head = 0
        self.count = 0

    def en_queue(self, value):
        if self.is_full():
            return False
        self.buf[(self.head + self.count) % len(self.buf)] = value
        self.count += 1
        return True

    def de_queue(self):
        if self.is_empty():
            return False
        self.head = (self.head + 1) % len(self.buf)
        self.count -= 1
        return True

    def front(self):
        return -1 if self.is_empty() else self.buf[self.head]

    def rear(self):
        return -1 if self.is_empty() else self.buf[(self.head + self.count - 1) % len(self.buf)]

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == len(self.buf)"""},
        ],
        "key_insight": "Tracking count avoids the 'full vs empty' ambiguity of head == tail.",
        "edge_cases": ["Wrap-around", "Operations on empty/full queue"],
    },
    {
        "id": "QUE-005", "title": "Shortest Subarray With Sum At Least K", "difficulty": "Hard",
        "pattern": "Monotonic Queue", "also": ["Prefix Sum"], "data_structure": "Deque",
        "prerequisites": ["SLW-003", "QUE-003"], "minutes": 45,
        "outcome": "Handle negatives with prefix sums + a monotonic increasing deque.",
        "source": "Classic (LeetCode 862)",
        "description": "Return the length of the shortest non-empty subarray of `nums` (negatives allowed) with sum >= k, "
                       "or -1 if none.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= n <= 10^5; 1 <= k <= 10^9",
        "hints": [
            "Why does the plain sliding window fail? Negatives break monotonicity.",
            "With prefix sums P, you need j > i with P[j] - P[i] >= k and j - i minimal.",
            "Keep candidate starts i in a deque with increasing P[i]: pop front while it satisfies; pop back while P[back] >= P[j].",
        ],
        "function": "shortest_subarray",
        "signature": "def shortest_subarray(nums: list[int], k: int) -> int:",
        "tests": [[[[1], 1], 1], [[[1, 2], 4], -1], [[[2, -1, 2], 3], 3], [[[84, -37, 32, 40, 95], 167], 3]],
        "approaches": [
            {"name": "All subarrays", "idea": "O(n²) prefix differences.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Prefix sums + monotonic deque", "idea": "Deque of increasing prefix sums.", "time": "O(n)", "space": "O(n)",
             "code": """from collections import deque

def shortest_subarray(nums, k):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    best = float('inf')
    dq = deque()
    for j, p in enumerate(prefix):
        while dq and p - prefix[dq[0]] >= k:
            best = min(best, j - dq.popleft())
        while dq and prefix[dq[-1]] >= p:
            dq.pop()
        dq.append(j)
    return -1 if best == float('inf') else best"""},
        ],
        "comparison": "Popping the front is safe: once start i works for end j, any later end gives a longer subarray. "
                      "Popping the back is safe: a later start with a smaller-or-equal prefix is strictly better.",
        "key_insight": "Monotonic deque = sliding window that survives negative numbers.",
        "edge_cases": ["Negative numbers", "No valid subarray"],
    },
    {
        "id": "QUE-006", "title": "Senate Voting Simulation", "difficulty": "Medium",
        "pattern": "Queue / Deque", "also": ["Greedy"], "data_structure": "Queue",
        "prerequisites": ["Queue"], "minutes": 25,
        "outcome": "Simulate rounds with two queues of indices; re-enqueue winners at index + n.",
        "source": "Classic (LeetCode 649 - Dota2 Senate)",
        "description": "Senators from parties 'R' and 'D' act in order, round after round. On their turn a senator bans "
                       "one opposing senator (who loses all future turns). When only one party remains, it wins. "
                       "Return 'Radiant' or 'Dire'.",
        "io": "Input: senate (str of 'R'/'D'). Output: 'Radiant' or 'Dire'.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Greedy: ban the NEXT opposing senator.", "Keep a queue of indices per party; the smaller index acts first."],
        "function": "predict_party_victory",
        "signature": "def predict_party_victory(senate: str) -> str:",
        "tests": [[["RD"], "Radiant"], [["RDD"], "Dire"], [["DDRRR"], "Dire"]],
        "approaches": [
            {"name": "Two queues", "idea": "Winner re-enters with index + n.", "time": "O(n)", "space": "O(n)",
             "code": """from collections import deque

def predict_party_victory(senate):
    n = len(senate)
    r = deque(i for i, c in enumerate(senate) if c == 'R')
    d = deque(i for i, c in enumerate(senate) if c == 'D')
    while r and d:
        ri, di = r.popleft(), d.popleft()
        if ri < di:
            r.append(ri + n)
        else:
            d.append(di + n)
    return 'Radiant' if r else 'Dire'"""},
        ],
        "key_insight": "Round-robin processes → queues; re-enqueue with an offset for the next round.",
        "edge_cases": ["Single senator"],
    },
    {
        "id": "QUE-007", "title": "Moving Average of a Stream", "difficulty": "Easy",
        "pattern": "Queue / Deque", "also": ["Design", "Sliding Window"], "data_structure": "Deque",
        "prerequisites": ["Queue"], "minutes": 10, "kind": "design",
        "outcome": "Maintain a running sum over a bounded queue.",
        "source": "Classic (LeetCode 346)",
        "description": "Design MovingAverage(size): next(val) returns the average of the last `size` values seen.",
        "io": "Class MovingAverage with next(val) -> float.",
        "constraints": "1 <= size <= 1000",
        "hints": ["Keep a running total; subtract the value that falls out."],
        "function": "MovingAverage", "compare": "float",
        "signature": "class MovingAverage:\n    def __init__(self, size: int):\n    def next(self, val: int) -> float:",
        "tests": [[["MovingAverage", "next", "next", "next", "next"], [[3], [1], [10], [3], [5]], [None, 1.0, 5.5, 4.666666666666667, 6.0]]],
        "approaches": [
            {"name": "Deque + running sum", "idea": "O(1) per value.", "time": "O(1)", "space": "O(size)",
             "code": """from collections import deque

class MovingAverage:
    def __init__(self, size):
        self.size = size
        self.q = deque()
        self.total = 0

    def next(self, val):
        self.q.append(val)
        self.total += val
        if len(self.q) > self.size:
            self.total -= self.q.popleft()
        return self.total / len(self.q)"""},
        ],
        "key_insight": "Fixed sliding window over a stream.",
        "edge_cases": ["Fewer than size values so far"],
    },
    {
        "id": "QUE-008", "title": "Reveal Cards in Increasing Order", "difficulty": "Medium",
        "pattern": "Queue / Deque", "data_structure": "Deque",
        "prerequisites": ["Queue"], "minutes": 25,
        "outcome": "Simulate a process on positions (indices) rather than values, then fill values.",
        "source": "Classic (LeetCode 950)",
        "description": "Order the `deck` so that repeatedly revealing the top card and moving the next top card to the "
                       "bottom reveals cards in increasing order. Return that ordering.",
        "io": "Input: deck (list[int], distinct). Output: list[int].",
        "constraints": "1 <= n <= 1000",
        "hints": ["Simulate the reveal process on the INDICES 0..n-1 to learn which position is revealed k-th.",
                  "Assign the k-th smallest card to that position."],
        "function": "deck_revealed_increasing",
        "signature": "def deck_revealed_increasing(deck: list[int]) -> list[int]:",
        "tests": [[[[17, 13, 11, 2, 3, 5, 7]], [2, 13, 3, 11, 5, 17, 7]], [[[1, 1000]], [1, 1000]], [[[5]], [5]]],
        "approaches": [
            {"name": "Simulate on indices", "idea": "Deque of positions follows the same moves.", "time": "O(n log n)", "space": "O(n)",
             "code": """from collections import deque

def deck_revealed_increasing(deck):
    n = len(deck)
    positions = deque(range(n))
    result = [0] * n
    for card in sorted(deck):
        result[positions.popleft()] = card
        if positions:
            positions.append(positions.popleft())
    return result"""},
        ],
        "key_insight": "Simulate the process on placeholders, then map values onto them.",
        "edge_cases": ["One or two cards"],
    },
    {
        "id": "QUE-009", "title": "Longest Subarray Within Absolute Limit", "difficulty": "Medium",
        "pattern": "Monotonic Queue", "also": ["Sliding Window"], "data_structure": "Deque",
        "prerequisites": ["QUE-003"], "minutes": 30,
        "outcome": "Track window max and min simultaneously with two monotonic deques.",
        "source": "Classic (LeetCode 1438)",
        "description": "Return the length of the longest contiguous subarray in which the absolute difference between "
                       "any two elements is <= `limit`.",
        "io": "Input: nums (list[int]), limit (int). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["The condition is max(window) - min(window) <= limit.",
                  "Maintain a decreasing deque for max and an increasing deque for min."],
        "function": "longest_subarray_limit",
        "signature": "def longest_subarray_limit(nums: list[int], limit: int) -> int:",
        "tests": [[[[8, 2, 4, 7], 4], 2], [[[10, 1, 2, 4, 7, 2], 5], 4], [[[4, 2, 2, 2, 4, 4, 2, 2], 0], 3]],
        "approaches": [
            {"name": "Window + two monotonic deques", "idea": "Shrink while max - min > limit.", "time": "O(n)", "space": "O(n)",
             "code": """from collections import deque

def longest_subarray_limit(nums, limit):
    maxq, minq = deque(), deque()
    l = best = 0
    for r, x in enumerate(nums):
        while maxq and maxq[-1] < x:
            maxq.pop()
        maxq.append(x)
        while minq and minq[-1] > x:
            minq.pop()
        minq.append(x)
        while maxq[0] - minq[0] > limit:
            if maxq[0] == nums[l]:
                maxq.popleft()
            if minq[0] == nums[l]:
                minq.popleft()
            l += 1
        best = max(best, r - l + 1)
    return best"""},
            {"name": "Sorted container / heaps", "idea": "Track extremes with heaps and lazy deletion.", "time": "O(n log n)", "space": "O(n)"},
        ],
        "key_insight": "Sliding window whose validity depends on max/min → monotonic deques.",
        "edge_cases": ["limit = 0", "Duplicates (keep equal values in deques)"],
    },
    {
        "id": "QUE-010", "title": "Jump Game With Max Score", "difficulty": "Medium",
        "pattern": "Monotonic Queue", "also": ["1D DP"], "data_structure": "Deque",
        "prerequisites": ["QUE-003", "1D DP"], "minutes": 35,
        "outcome": "Optimise a DP transition 'max over the last k states' with a monotonic deque.",
        "source": "Classic (LeetCode 1696 - Jump Game VI)",
        "description": "Start at index 0 of `nums`. From i you may jump to any index in [i+1, i+k]. Your score is the "
                       "sum of values at visited indices. Return the maximum score reaching the last index.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= n, k <= 10^5",
        "hints": ["dp[i] = nums[i] + max(dp[i-k .. i-1]).", "That max is a sliding window maximum."],
        "function": "max_result",
        "signature": "def max_result(nums: list[int], k: int) -> int:",
        "tests": [[[[1, -1, -2, 4, -7, 3], 2], 7], [[[10, -5, -2, 4, 0, 3], 3], 17], [[[1, -5, -20, 4, -1, 3, -6, -3], 2], 0]],
        "approaches": [
            {"name": "Plain DP", "idea": "Scan the previous k states.", "time": "O(n·k)", "space": "O(n)"},
            {"name": "DP + monotonic deque", "idea": "Deque holds indices with decreasing dp.", "time": "O(n)", "space": "O(n)",
             "code": """from collections import deque

def max_result(nums, k):
    n = len(nums)
    dp = [0] * n
    dp[0] = nums[0]
    dq = deque([0])
    for i in range(1, n):
        if dq[0] < i - k:
            dq.popleft()
        dp[i] = nums[i] + dp[dq[0]]
        while dq and dp[dq[-1]] <= dp[i]:
            dq.pop()
        dq.append(i)
    return dp[-1]"""},
        ],
        "key_insight": "Patterns compose: DP for structure, monotonic deque for speed.",
        "edge_cases": ["k >= n", "All negative values"],
    },
    {
        "id": "QUE-011", "title": "Time to Buy Tickets", "difficulty": "Easy",
        "pattern": "Queue / Deque", "also": ["Brute Force / Simulation"], "data_structure": "Queue",
        "prerequisites": ["Queue"], "minutes": 15,
        "outcome": "Replace a step-by-step simulation with a direct counting formula.",
        "source": "Classic (LeetCode 2073)",
        "description": "People stand in a queue; person i wants `tickets[i]` tickets. Each second the front person buys "
                       "one ticket and, if they need more, goes to the back. Return the time when person `k` finishes.",
        "io": "Input: tickets (list[int]), k (int). Output: int.",
        "constraints": "1 <= n <= 100; 1 <= tickets[i] <= 100",
        "hints": ["Simulation with a deque works.", "Direct count: people before k buy min(t, tickets[k]); after k buy min(t, tickets[k]-1)."],
        "function": "time_required_to_buy",
        "signature": "def time_required_to_buy(tickets: list[int], k: int) -> int:",
        "tests": [[[[2, 3, 2], 2], 6], [[[5, 1, 1, 1], 0], 8], [[[1], 0], 1]],
        "approaches": [
            {"name": "Deque simulation", "idea": "Simulate every second.", "time": "O(n · max)", "space": "O(n)"},
            {"name": "Counting formula", "idea": "Sum each person's purchases before k finishes.", "time": "O(n)", "space": "O(1)",
             "code": """def time_required_to_buy(tickets, k):
    need = tickets[k]
    return sum(min(t, need if i <= k else need - 1) for i, t in enumerate(tickets))"""},
        ],
        "key_insight": "Simulate first to understand, then look for a closed form.",
        "edge_cases": ["k is first in line"],
    },
]
