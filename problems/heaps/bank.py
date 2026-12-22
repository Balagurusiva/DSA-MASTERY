"""Heaps: top-k, k-way merge, two heaps, greedy scheduling with priority queues."""

PROBLEMS = [
    {
        "id": "HEP-001", "title": "Kth Largest in a Stream", "difficulty": "Easy",
        "pattern": "Heap / Top-K", "also": ["Design"], "data_structure": "Heap",
        "prerequisites": ["heapq"], "minutes": 15, "kind": "design",
        "outcome": "Keep a size-k min-heap whose root is the k-th largest.",
        "source": "Classic (LeetCode 703)",
        "description": "Design KthLargest(k, nums): add(val) adds a value to the stream and returns the current k-th "
                       "largest element.",
        "io": "Class KthLargest with add(val) -> int.",
        "constraints": "1 <= k <= 10^4; at least k elements exist when add is called",
        "hints": ["A min-heap of the k largest values: its smallest element is the k-th largest overall."],
        "function": "KthLargest",
        "signature": "class KthLargest:\n    def __init__(self, k: int, nums: list[int]):\n    def add(self, val: int) -> int:",
        "tests": [[["KthLargest", "add", "add", "add", "add", "add"], [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]], [None, 4, 5, 5, 8, 8]]],
        "approaches": [
            {"name": "Size-k min-heap", "idea": "Push, pop if larger than k.", "time": "O(log k) per add", "space": "O(k)",
             "code": """import heapq

class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]"""},
        ],
        "key_insight": "k largest → min-heap of size k (counter-intuitive but crucial).",
        "edge_cases": ["Initial nums shorter than k"],
    },
    {
        "id": "HEP-002", "title": "Last Stone Weight", "difficulty": "Easy",
        "pattern": "Heap / Top-K", "data_structure": "Heap",
        "prerequisites": ["heapq"], "minutes": 10,
        "outcome": "Simulate 'repeatedly take the largest' with a max-heap (negated values in Python).",
        "source": "Classic (LeetCode 1046)",
        "description": "Repeatedly smash the two heaviest stones x <= y: if equal both vanish, else a stone of weight "
                       "y - x remains. Return the weight of the last stone or 0.",
        "io": "Input: stones (list[int]). Output: int.",
        "constraints": "1 <= n <= 30",
        "hints": ["Python heapq is a min-heap: push negatives to simulate a max-heap."],
        "function": "last_stone_weight",
        "signature": "def last_stone_weight(stones: list[int]) -> int:",
        "tests": [[[[2, 7, 4, 1, 8, 1]], 1], [[[1]], 1], [[[3, 3]], 0]],
        "approaches": [
            {"name": "Sort every round", "idea": "Re-sort after each smash.", "time": "O(n² log n)", "space": "O(1)"},
            {"name": "Max-heap", "idea": "Negated min-heap.", "time": "O(n log n)", "space": "O(n)",
             "code": """import heapq

def last_stone_weight(stones):
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        y, x = -heapq.heappop(heap), -heapq.heappop(heap)
        if y != x:
            heapq.heappush(heap, -(y - x))
    return -heap[0] if heap else 0"""},
        ],
        "key_insight": "Repeated extract-max with insertions → heap.",
        "edge_cases": ["All stones cancel"],
    },
    {
        "id": "HEP-003", "title": "K Closest Points to Origin", "difficulty": "Medium",
        "pattern": "Heap / Top-K", "also": ["Sorting", "Divide and Conquer"], "data_structure": "Heap",
        "prerequisites": ["HEP-001"], "minutes": 15,
        "outcome": "Top-k smallest with a size-k max-heap; know sort and quickselect alternatives.",
        "source": "Classic (LeetCode 973)",
        "description": "Return the k points closest to (0, 0) by Euclidean distance. Any order (answer is unique).",
        "io": "Input: points (list[[x, y]]), k (int). Output: list of points.",
        "constraints": "1 <= k <= n <= 10^4",
        "hints": ["Compare squared distances — no sqrt needed."],
        "function": "k_closest", "compare": "unordered",
        "signature": "def k_closest(points: list[list[int]], k: int) -> list[list[int]]:",
        "tests": [[[[[1, 3], [-2, 2]], 1], [[-2, 2]]], [[[[3, 3], [5, -1], [-2, 4]], 2], [[3, 3], [-2, 4]]]],
        "approaches": [
            {"name": "Sort by distance", "idea": "sorted(points, key=dist)[:k].", "time": "O(n log n)", "space": "O(n)",
             "code": """def k_closest(points, k):
    return sorted(points, key=lambda p: p[0] ** 2 + p[1] ** 2)[:k]"""},
            {"name": "Size-k max-heap", "idea": "Evict the farthest when size exceeds k.", "time": "O(n log k)", "space": "O(k)",
             "code": """import heapq

def k_closest(points, k):
    heap = []
    for x, y in points:
        heapq.heappush(heap, (-(x * x + y * y), x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]"""},
            {"name": "Quickselect", "idea": "Partition by distance.", "time": "O(n) average", "space": "O(1)"},
        ],
        "key_insight": "k smallest → max-heap of size k (mirror of k largest).",
        "edge_cases": ["k = n"],
    },
    {
        "id": "HEP-004", "title": "Top K Frequent Words", "difficulty": "Medium",
        "pattern": "Heap / Top-K", "also": ["Frequency Counting", "Sorting"], "data_structure": "Heap",
        "prerequisites": ["HSH-004"], "minutes": 20,
        "outcome": "Handle tie-breaking order (frequency desc, then lexicographic asc).",
        "source": "Classic (LeetCode 692)",
        "description": "Return the k most frequent words, sorted by frequency (high to low); ties broken alphabetically.",
        "io": "Input: words (list[str]), k (int). Output: list[str].",
        "constraints": "1 <= n <= 500",
        "hints": ["Sort key (-count, word) does both orders at once."],
        "function": "top_k_frequent_words",
        "signature": "def top_k_frequent_words(words: list[str], k: int) -> list[str]:",
        "tests": [[[["i", "love", "leetcode", "i", "love", "coding"], 2], ["i", "love"]],
                  [[["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 4], ["the", "is", "sunny", "day"]]],
        "approaches": [
            {"name": "Sort with tuple key", "idea": "(-count, word).", "time": "O(n log n)", "space": "O(n)",
             "code": """from collections import Counter

def top_k_frequent_words(words, k):
    c = Counter(words)
    return sorted(c, key=lambda w: (-c[w], w))[:k]"""},
            {"name": "heapq.nsmallest with the same key", "idea": "Avoid sorting everything.", "time": "O(n log k)", "space": "O(n)",
             "code": """import heapq
from collections import Counter

def top_k_frequent_words(words, k):
    c = Counter(words)
    return heapq.nsmallest(k, c, key=lambda w: (-c[w], w))"""},
        ],
        "key_insight": "Express complex orderings as tuple keys.",
        "edge_cases": ["Ties in frequency"],
    },
    {
        "id": "HEP-005", "title": "Task Scheduler With Cooldown", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Heap / Top-K"], "data_structure": "Heap",
        "prerequisites": ["HEP-002"], "minutes": 30,
        "outcome": "See both a heap simulation and a counting formula for the same greedy idea.",
        "source": "Classic (LeetCode 621)",
        "description": "CPU tasks (letters) each take one unit. The same task needs at least `n` units between runs. "
                       "Return the minimum units (including idle) to finish all tasks.",
        "io": "Input: tasks (list[str]), n (int). Output: int.",
        "constraints": "1 <= len(tasks) <= 10^4; 0 <= n <= 100",
        "hints": ["The most frequent task dictates the skeleton: (max_count - 1) blocks of (n + 1) slots.",
                  "Add the number of tasks tied for max count; the answer is at least len(tasks)."],
        "function": "least_interval",
        "signature": "def least_interval(tasks: list[str], n: int) -> int:",
        "tests": [[[["A", "A", "A", "B", "B", "B"], 2], 8], [[["A", "C", "A", "B", "D", "B"], 1], 6], [[["A", "A", "A", "B", "B", "B"], 3], 10], [[["A", "A"], 0], 2]],
        "approaches": [
            {"name": "Heap simulation", "idea": "Each cycle of n+1 runs the most frequent available tasks.", "time": "O(T log 26)", "space": "O(26)",
             "code": """import heapq
from collections import Counter

def least_interval(tasks, n):
    heap = [-c for c in Counter(tasks).values()]
    heapq.heapify(heap)
    time = 0
    while heap:
        cycle = []
        for _ in range(n + 1):
            if heap:
                cycle.append(heapq.heappop(heap) + 1)
        for c in cycle:
            if c < 0:
                heapq.heappush(heap, c)
        time += n + 1 if heap else len(cycle)
    return time"""},
            {"name": "Counting formula", "idea": "max(len(tasks), (max_f - 1)(n + 1) + ties).", "time": "O(T)", "space": "O(26)",
             "code": """from collections import Counter

def least_interval(tasks, n):
    counts = Counter(tasks).values()
    max_f = max(counts)
    ties = sum(1 for c in counts if c == max_f)
    return max(len(tasks), (max_f - 1) * (n + 1) + ties)"""},
        ],
        "comparison": "The formula is O(T) but requires the insight; the heap simulation is easier to derive under "
                      "pressure. Derive the simulation, then look for the formula.",
        "key_insight": "The bottleneck resource (most frequent task) determines the answer.",
        "edge_cases": ["n = 0", "Many distinct tasks (no idle time)"],
    },
    {
        "id": "HEP-006", "title": "Median of a Data Stream", "difficulty": "Hard",
        "pattern": "Two Heaps", "also": ["Design"], "data_structure": "Heap",
        "prerequisites": ["HEP-001"], "minutes": 35, "kind": "design", "compare": "float",
        "outcome": "Balance a max-heap (lower half) and a min-heap (upper half).",
        "source": "Classic (LeetCode 295)",
        "description": "Design MedianFinder: add_num(num) adds a number; find_median() returns the median of all numbers so far.",
        "io": "Class MedianFinder with add_num(num) -> None and find_median() -> float.",
        "constraints": "up to 5·10^4 calls; find_median only after at least one add",
        "hints": ["Keep the smaller half in a max-heap and the larger half in a min-heap.",
                  "Sizes differ by at most 1; the median comes from the heap tops."],
        "function": "MedianFinder",
        "signature": "class MedianFinder:\n    def __init__(self):\n    def add_num(self, num: int) -> None:\n    def find_median(self) -> float:",
        "tests": [[["MedianFinder", "add_num", "add_num", "find_median", "add_num", "find_median"], [[], [1], [2], [], [3], []], [None, None, None, 1.5, None, 2.0]],
                  [["MedianFinder", "add_num", "find_median", "add_num", "find_median", "add_num", "find_median"], [[], [5], [], [-1], [], [10], []], [None, None, 5.0, None, 2.0, None, 5.0]]],
        "approaches": [
            {"name": "Sorted insert", "idea": "bisect.insort keeps a sorted list.", "time": "O(n) add, O(1) median", "space": "O(n)"},
            {"name": "Two heaps", "idea": "low = max-heap, high = min-heap, balanced.", "time": "O(log n) add, O(1) median", "space": "O(n)",
             "code": """import heapq

class MedianFinder:
    def __init__(self):
        self.low = []   # max-heap (negated)
        self.high = []  # min-heap

    def add_num(self, num):
        heapq.heappush(self.low, -num)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def find_median(self):
        if len(self.low) > len(self.high):
            return float(-self.low[0])
        return (-self.low[0] + self.high[0]) / 2"""},
        ],
        "key_insight": "The median splits data into halves — maintain each half's extreme.",
        "edge_cases": ["Odd vs even counts", "Negative numbers"],
    },
    {
        "id": "HEP-007", "title": "Kth Smallest in a Sorted Matrix", "difficulty": "Medium",
        "pattern": "K-way Merge", "also": ["Binary Search on Answer"], "data_structure": "Heap",
        "prerequisites": ["LNK-012"], "minutes": 30,
        "outcome": "Treat rows as sorted lists and k-way merge, or binary search on value.",
        "source": "Classic (LeetCode 378)",
        "description": "Each row and column of n×n `matrix` is sorted ascending. Return the k-th smallest element.",
        "io": "Input: matrix (list[list[int]]), k (int). Output: int.",
        "constraints": "1 <= n <= 300",
        "hints": ["Push the first element of each row; pop k times, pushing the next in that row.",
                  "Alternatively binary search the value and count elements <= mid in O(n)."],
        "function": "kth_smallest_matrix",
        "signature": "def kth_smallest_matrix(matrix: list[list[int]], k: int) -> int:",
        "tests": [[[[[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8], 13], [[[[-5]], 1], -5], [[[[1, 2], [1, 3]], 2], 1]],
        "approaches": [
            {"name": "K-way merge with heap", "idea": "Pop k times.", "time": "O(k log n)", "space": "O(n)",
             "code": """import heapq

def kth_smallest_matrix(matrix, k):
    heap = [(row[0], r, 0) for r, row in enumerate(matrix)]
    heapq.heapify(heap)
    for _ in range(k - 1):
        val, r, c = heapq.heappop(heap)
        if c + 1 < len(matrix[r]):
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return heap[0][0]"""},
            {"name": "Binary search on value", "idea": "Count <= mid by walking from bottom-left.", "time": "O(n log(max-min))", "space": "O(1)"},
        ],
        "key_insight": "Several sorted sequences → k-way merge.",
        "edge_cases": ["Duplicates", "k = 1 or n²"],
    },
    {
        "id": "HEP-008", "title": "Reorganize String", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Heap / Top-K"], "data_structure": "Heap",
        "prerequisites": ["HEP-005"], "minutes": 25,
        "outcome": "Greedily place the most frequent remaining character that differs from the last one.",
        "source": "Classic (LeetCode 767)",
        "description": "Rearrange `s` so no two adjacent characters are equal. Return any valid arrangement, or '' if impossible.",
        "io": "Input: s (str). Output: str (any valid answer) or ''.",
        "constraints": "1 <= len(s) <= 500",
        "hints": ["Impossible iff some character appears more than ceil(n/2) times.",
                  "Pop the most frequent; hold it back one step so it can't be placed twice in a row."],
        "function": "reorganize_string",
        "check": "from collections import Counter\ndef check(args, result, expected):\n    s = args[0]\n    if expected == '':\n        return result == ''\n    return isinstance(result, str) and Counter(result) == Counter(s) and all(a != b for a, b in zip(result, result[1:]))",
        "signature": "def reorganize_string(s: str) -> str:",
        "tests": [[["aab"], "aba"], [["aaab"], ""], [["vvvlo"], "vlvov"], [["a"], "a"]],
        "approaches": [
            {"name": "Max-heap with hold-back", "idea": "Re-insert the previous char after placing a new one.", "time": "O(n log 26)", "space": "O(26)",
             "code": """import heapq
from collections import Counter

def reorganize_string(s):
    heap = [(-c, ch) for ch, c in Counter(s).items()]
    heapq.heapify(heap)
    out = []
    held = None
    while heap:
        c, ch = heapq.heappop(heap)
        out.append(ch)
        if held:
            heapq.heappush(heap, held)
            held = None
        if c + 1 < 0:
            held = (c + 1, ch)
    return '' if held else ''.join(out)"""},
            {"name": "Fill even indices first", "idea": "Place the most frequent char at 0, 2, 4, ... then the rest.", "time": "O(n)", "space": "O(n)"},
        ],
        "key_insight": "Greedy on the most constrained element (highest count) first.",
        "edge_cases": ["Impossible input", "Single character"],
    },
    {
        "id": "HEP-009", "title": "Minimum Cost to Connect Sticks", "difficulty": "Medium",
        "pattern": "Greedy", "also": ["Heap / Top-K"], "data_structure": "Heap",
        "prerequisites": ["HEP-002"], "minutes": 15,
        "outcome": "Huffman-style greedy: always merge the two smallest.",
        "source": "Classic (LeetCode 1167)",
        "description": "Joining sticks of lengths x and y costs x + y and produces a stick of length x + y. Return the "
                       "minimum total cost to join all `sticks` into one.",
        "io": "Input: sticks (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Early merges are paid for repeatedly — keep them small."],
        "function": "connect_sticks",
        "signature": "def connect_sticks(sticks: list[int]) -> int:",
        "tests": [[[[2, 4, 3]], 14], [[[1, 8, 3, 5]], 30], [[[5]], 0]],
        "approaches": [
            {"name": "Min-heap merging", "idea": "Pop two smallest, push their sum.", "time": "O(n log n)", "space": "O(n)",
             "code": """import heapq

def connect_sticks(sticks):
    heapq.heapify(sticks)
    cost = 0
    while len(sticks) > 1:
        s = heapq.heappop(sticks) + heapq.heappop(sticks)
        cost += s
        heapq.heappush(sticks, s)
    return cost"""},
        ],
        "key_insight": "Items merged early are counted many times — merge the smallest first.",
        "edge_cases": ["Single stick costs 0"],
    },
    {
        "id": "HEP-010", "title": "Maximise Capital (IPO)", "difficulty": "Hard",
        "pattern": "Two Heaps", "also": ["Greedy"], "data_structure": "Heap",
        "prerequisites": ["HEP-006"], "minutes": 35,
        "outcome": "Unlock items by a threshold (sorted pointer) and greedily take the best unlocked one (heap).",
        "source": "Classic (LeetCode 502)",
        "description": "You may finish at most `k` projects. Project i needs capital[i] to start and adds profits[i] to "
                       "your capital. Starting with capital `w`, return the maximum final capital.",
        "io": "Input: k, w (int), profits, capital (list[int]). Output: int.",
        "constraints": "1 <= k <= 10^5; 1 <= n <= 10^5",
        "hints": ["Sort projects by required capital.", "Push all affordable projects' profits into a max-heap; take the best."],
        "function": "find_maximized_capital",
        "signature": "def find_maximized_capital(k: int, w: int, profits: list[int], capital: list[int]) -> int:",
        "tests": [[[2, 0, [1, 2, 3], [0, 1, 1]], 4], [[3, 0, [1, 2, 3], [0, 1, 2]], 6], [[1, 0, [1, 2], [1, 1]], 0]],
        "approaches": [
            {"name": "Sort + max-heap", "idea": "Unlock with a pointer, choose with a heap.", "time": "O(n log n)", "space": "O(n)",
             "code": """import heapq

def find_maximized_capital(k, w, profits, capital):
    projects = sorted(zip(capital, profits))
    available, i = [], 0
    for _ in range(k):
        while i < len(projects) and projects[i][0] <= w:
            heapq.heappush(available, -projects[i][1])
            i += 1
        if not available:
            break
        w -= heapq.heappop(available)
    return w"""},
        ],
        "key_insight": "Threshold-gated choices: sorted pointer to unlock, heap to choose.",
        "edge_cases": ["No affordable project"],
    },
    {
        "id": "HEP-011", "title": "Furthest Building You Can Reach", "difficulty": "Medium",
        "pattern": "Heap / Top-K", "also": ["Greedy"], "data_structure": "Heap",
        "prerequisites": ["HEP-001"], "minutes": 30,
        "outcome": "Greedy with regret: tentatively use ladders, swap the smallest climb to bricks when out of ladders.",
        "source": "Classic (LeetCode 1642)",
        "description": "Moving from building i to i+1 requires climbing heights[i+1] - heights[i] if positive, paid with "
                       "that many bricks or one ladder. Return the furthest building index you can reach.",
        "io": "Input: heights (list[int]), bricks, ladders (int). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["Ladders should cover the LARGEST climbs.", "Keep a min-heap of climbs assigned to ladders; when it exceeds ladders, pay the smallest with bricks."],
        "function": "furthest_building",
        "signature": "def furthest_building(heights: list[int], bricks: int, ladders: int) -> int:",
        "tests": [[[[4, 2, 7, 6, 9, 14, 12], 5, 1], 4], [[[4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2], 7], [[[14, 3, 19, 3], 17, 0], 3]],
        "approaches": [
            {"name": "Min-heap of ladder climbs", "idea": "Reassign the smallest ladder climb to bricks.", "time": "O(n log L)", "space": "O(L)",
             "code": """import heapq

def furthest_building(heights, bricks, ladders):
    heap = []
    for i in range(len(heights) - 1):
        climb = heights[i + 1] - heights[i]
        if climb <= 0:
            continue
        heapq.heappush(heap, climb)
        if len(heap) > ladders:
            bricks -= heapq.heappop(heap)
            if bricks < 0:
                return i
    return len(heights) - 1"""},
        ],
        "key_insight": "Make a tentative greedy choice and fix it later when you learn more (regret).",
        "edge_cases": ["No climbs", "Zero ladders"],
    },
    {
        "id": "HEP-012", "title": "Smallest Range Covering K Lists", "difficulty": "Hard",
        "pattern": "K-way Merge", "also": ["Sliding Window"], "data_structure": "Heap",
        "prerequisites": ["HEP-007"], "minutes": 40,
        "outcome": "Keep one pointer per list in a heap and track the current max to evaluate ranges.",
        "source": "Classic (LeetCode 632)",
        "description": "Given k sorted lists, return the smallest range [a, b] containing at least one number from each "
                       "list. Smaller means smaller b - a, then smaller a.",
        "io": "Input: nums (list of sorted lists). Output: [a, b].",
        "constraints": "1 <= k <= 3500",
        "hints": ["Hold one element from each list: range = [heap min, current max].",
                  "Advance the list that provides the minimum; stop when a list runs out."],
        "function": "smallest_range",
        "signature": "def smallest_range(nums: list[list[int]]) -> list[int]:",
        "tests": [[[[[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]], [20, 24]], [[[[1, 2, 3], [1, 2, 3], [1, 2, 3]]], [1, 1]]],
        "approaches": [
            {"name": "Heap of fronts + running max", "idea": "Always advance the minimum.", "time": "O(N log k)", "space": "O(k)",
             "code": """import heapq

def smallest_range(nums):
    heap = [(lst[0], i, 0) for i, lst in enumerate(nums)]
    heapq.heapify(heap)
    hi = max(lst[0] for lst in nums)
    best = [heap[0][0], hi]
    while True:
        lo, i, j = heapq.heappop(heap)
        if hi - lo < best[1] - best[0]:
            best = [lo, hi]
        if j + 1 == len(nums[i]):
            return best
        nxt = nums[i][j + 1]
        hi = max(hi, nxt)
        heapq.heappush(heap, (nxt, i, j + 1))"""},
        ],
        "key_insight": "The only way to shrink the range is to raise the minimum.",
        "edge_cases": ["Identical lists"],
    },
    {
        "id": "HEP-013", "title": "Nth Ugly Number", "difficulty": "Medium",
        "pattern": "Heap / Top-K", "also": ["1D DP"], "data_structure": "Heap",
        "prerequisites": ["heapq"], "minutes": 25,
        "outcome": "Generate a sorted sequence from multipliers using a heap or three pointers.",
        "source": "Classic (LeetCode 264)",
        "description": "Ugly numbers have only 2, 3, 5 as prime factors (1 is ugly). Return the n-th ugly number.",
        "io": "Input: n (int). Output: int.",
        "constraints": "1 <= n <= 1690",
        "hints": ["Every ugly number is 2, 3 or 5 times a smaller ugly number.",
                  "Pop the smallest from a heap, push its ×2, ×3, ×5 (skip duplicates)."],
        "function": "nth_ugly_number",
        "signature": "def nth_ugly_number(n: int) -> int:",
        "tests": [[[10], 12], [[1], 1], [[15], 24]],
        "approaches": [
            {"name": "Min-heap with seen set", "idea": "Generate in order.", "time": "O(n log n)", "space": "O(n)",
             "code": """import heapq

def nth_ugly_number(n):
    heap, seen = [1], {1}
    for _ in range(n - 1):
        x = heapq.heappop(heap)
        for f in (2, 3, 5):
            if x * f not in seen:
                seen.add(x * f)
                heapq.heappush(heap, x * f)
    return heap[0]"""},
            {"name": "Three pointers DP", "idea": "dp[i] = min(dp[p2]*2, dp[p3]*3, dp[p5]*5).", "time": "O(n)", "space": "O(n)",
             "code": """def nth_ugly_number(n):
    dp = [1] * n
    p2 = p3 = p5 = 0
    for i in range(1, n):
        dp[i] = min(dp[p2] * 2, dp[p3] * 3, dp[p5] * 5)
        if dp[i] == dp[p2] * 2:
            p2 += 1
        if dp[i] == dp[p3] * 3:
            p3 += 1
        if dp[i] == dp[p5] * 5:
            p5 += 1
    return dp[-1]"""},
        ],
        "comparison": "The pointer version is a 3-way merge of the sequences ugly×2, ugly×3, ugly×5.",
        "key_insight": "Generated sorted sequences = merging multiplied copies of themselves.",
        "edge_cases": ["n = 1", "Duplicates like 6 = 2×3 = 3×2"],
    },
]
