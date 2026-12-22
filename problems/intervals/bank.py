"""Intervals: sort by start/end, merge, sweep line, heaps of end times, design."""

PROBLEMS = [
    {
        "id": "INT-001", "title": "Merge Intervals", "difficulty": "Medium",
        "pattern": "Intervals", "also": ["Sorting"], "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 20,
        "outcome": "Sort by start; overlapping intervals become adjacent and can be merged in one pass.",
        "source": "Classic (LeetCode 56)",
        "description": "Merge all overlapping intervals and return the non-overlapping result sorted by start.",
        "io": "Input: intervals (list of [start, end]). Output: list of [start, end].",
        "constraints": "1 <= n <= 10^4",
        "hints": ["After sorting by start, an interval overlaps the last merged one iff start <= last_end."],
        "function": "merge_intervals",
        "signature": "def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:",
        "tests": [[[[[1, 3], [2, 6], [8, 10], [15, 18]]], [[1, 6], [8, 10], [15, 18]]], [[[[1, 4], [4, 5]]], [[1, 5]]], [[[[1, 4], [2, 3]]], [[1, 4]]]],
        "approaches": [
            {"name": "Compare all pairs repeatedly", "idea": "Merge until nothing changes.", "time": "O(n²) or worse", "space": "O(n)"},
            {"name": "Sort + single pass", "idea": "Extend the last merged interval.", "time": "O(n log n)", "space": "O(n)",
             "code": """def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged"""},
        ],
        "comparison": "Sorting creates the invariant that only the most recent merged interval can overlap the next one.",
        "key_insight": "Sorting turns a pairwise problem into a neighbour problem.",
        "edge_cases": ["Touching intervals [1,4],[4,5]", "Contained intervals"],
    },
    {
        "id": "INT-002", "title": "Insert Interval", "difficulty": "Medium",
        "pattern": "Intervals", "data_structure": "Array",
        "prerequisites": ["INT-001"], "minutes": 20,
        "outcome": "Three-phase scan: before, overlapping (merge), after.",
        "source": "Classic (LeetCode 57)",
        "description": "`intervals` are sorted and non-overlapping. Insert `new_interval`, merging if needed, and return the result.",
        "io": "Input: intervals, new_interval. Output: list of intervals.",
        "constraints": "0 <= n <= 10^4",
        "hints": ["Add all intervals ending before new starts; merge all that overlap; add the rest."],
        "function": "insert_interval",
        "signature": "def insert_interval(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:",
        "tests": [[[[[1, 3], [6, 9]], [2, 5]], [[1, 5], [6, 9]]], [[[[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]], [[1, 2], [3, 10], [12, 16]]], [[[], [5, 7]], [[5, 7]]]],
        "approaches": [
            {"name": "Linear three-phase scan", "idea": "No sort needed.", "time": "O(n)", "space": "O(n)",
             "code": """def insert_interval(intervals, new_interval):
    out, i, n = [], 0, len(intervals)
    start, end = new_interval
    while i < n and intervals[i][1] < start:
        out.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    out.append([start, end])
    out.extend(intervals[i:])
    return out"""},
        ],
        "key_insight": "Exploit existing sorted order instead of re-sorting.",
        "edge_cases": ["Empty list", "Insert at either end"],
    },
    {
        "id": "INT-003", "title": "Non-overlapping Intervals", "difficulty": "Medium",
        "pattern": "Intervals", "also": ["Greedy"], "data_structure": "Array",
        "prerequisites": ["GRD-006"], "minutes": 20,
        "outcome": "Max number of non-overlapping intervals (earliest end) → minimum removals.",
        "source": "Classic (LeetCode 435)",
        "description": "Return the minimum number of intervals to remove so the rest don't overlap (touching is fine).",
        "io": "Input: intervals. Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["Keep as many as possible: sort by end, keep each interval starting at or after the last kept end."],
        "function": "erase_overlap_intervals",
        "signature": "def erase_overlap_intervals(intervals: list[list[int]]) -> int:",
        "tests": [[[[[1, 2], [2, 3], [3, 4], [1, 3]]], 1], [[[[1, 2], [1, 2], [1, 2]]], 2], [[[[1, 2], [2, 3]]], 0]],
        "approaches": [
            {"name": "Earliest-end greedy", "idea": "Count kept intervals.", "time": "O(n log n)", "space": "O(1)",
             "code": """def erase_overlap_intervals(intervals):
    intervals.sort(key=lambda x: x[1])
    kept, last_end = 0, float('-inf')
    for start, end in intervals:
        if start >= last_end:
            kept += 1
            last_end = end
    return len(intervals) - kept"""},
            {"name": "DP like LIS", "idea": "Longest chain of compatible intervals.", "time": "O(n²)", "space": "O(n)"},
        ],
        "key_insight": "Minimum removals = total - maximum compatible set.",
        "edge_cases": ["Identical intervals"],
    },
    {
        "id": "INT-004", "title": "Can Attend All Meetings", "difficulty": "Easy",
        "pattern": "Intervals", "also": ["Sorting"], "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 10,
        "outcome": "Detect any overlap by sorting and checking neighbours.",
        "source": "Classic (LeetCode 252 - Meeting Rooms)",
        "description": "Return True if a person can attend all meetings (no two overlap; touching is fine).",
        "io": "Input: intervals. Output: bool.",
        "constraints": "0 <= n <= 10^4",
        "hints": ["Sort by start; check each meeting starts after the previous ends."],
        "function": "can_attend_meetings",
        "signature": "def can_attend_meetings(intervals: list[list[int]]) -> bool:",
        "tests": [[[[[0, 30], [5, 10], [15, 20]]], False], [[[[7, 10], [2, 4]]], True], [[[]], True]],
        "approaches": [
            {"name": "Sort + neighbour check", "idea": "Any overlap appears between neighbours.", "time": "O(n log n)", "space": "O(1)",
             "code": """def can_attend_meetings(intervals):
    intervals.sort()
    return all(intervals[i][0] >= intervals[i - 1][1] for i in range(1, len(intervals)))"""},
        ],
        "key_insight": "After sorting by start, only adjacent intervals need checking.",
        "edge_cases": ["No meetings"],
    },
    {
        "id": "INT-005", "title": "Minimum Meeting Rooms", "difficulty": "Medium",
        "pattern": "Intervals", "also": ["Heap / Top-K"], "data_structure": "Heap",
        "prerequisites": ["INT-004", "Heap"], "minutes": 25,
        "outcome": "Track concurrent intervals with a min-heap of end times or a sweep line.",
        "source": "Classic (LeetCode 253 - Meeting Rooms II)",
        "description": "Return the minimum number of rooms needed to hold all meetings.",
        "io": "Input: intervals. Output: int.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Sort by start. Keep a min-heap of end times of ongoing meetings; reuse a room if its meeting ended.",
                  "Alternatively: +1 at each start, -1 at each end; the max running sum is the answer."],
        "function": "min_meeting_rooms",
        "signature": "def min_meeting_rooms(intervals: list[list[int]]) -> int:",
        "tests": [[[[[0, 30], [5, 10], [15, 20]]], 2], [[[[7, 10], [2, 4]]], 1], [[[[1, 5], [2, 6], [3, 7], [5, 8]]], 3]],
        "approaches": [
            {"name": "Min-heap of end times", "idea": "Heap size = rooms in use.", "time": "O(n log n)", "space": "O(n)",
             "code": """import heapq

def min_meeting_rooms(intervals):
    intervals.sort()
    ends = []
    for start, end in intervals:
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)
        else:
            heapq.heappush(ends, end)
    return len(ends)"""},
            {"name": "Sweep line", "idea": "Sorted starts and ends with two pointers.", "time": "O(n log n)", "space": "O(n)",
             "code": """def min_meeting_rooms(intervals):
    starts = sorted(s for s, _ in intervals)
    ends = sorted(e for _, e in intervals)
    rooms = best = j = 0
    for s in starts:
        while j < len(ends) and ends[j] <= s:
            rooms -= 1
            j += 1
        rooms += 1
        best = max(best, rooms)
    return best"""},
        ],
        "comparison": "Both compute the maximum number of overlapping intervals at any time.",
        "key_insight": "Max concurrency = sweep line over sorted events.",
        "edge_cases": ["Meeting ending exactly when another starts"],
    },
    {
        "id": "INT-006", "title": "Interval List Intersections", "difficulty": "Medium",
        "pattern": "Intervals", "also": ["Two Pointers"], "data_structure": "Array",
        "prerequisites": ["INT-001"], "minutes": 20,
        "outcome": "Two pointers over two sorted interval lists; advance the one ending first.",
        "source": "Classic (LeetCode 986)",
        "description": "Two lists of sorted, disjoint closed intervals. Return their intersection.",
        "io": "Input: first, second (lists of intervals). Output: list of intervals.",
        "constraints": "0 <= lengths <= 1000",
        "hints": ["Intersection of [a1, a2] and [b1, b2] is [max(a1, b1), min(a2, b2)] if non-empty.",
                  "Advance whichever interval ends first."],
        "function": "interval_intersection",
        "signature": "def interval_intersection(first: list[list[int]], second: list[list[int]]) -> list[list[int]]:",
        "tests": [[[[[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]], [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]],
                  [[[[1, 3], [5, 9]], []], []]],
        "approaches": [
            {"name": "Two pointers", "idea": "Compute overlap; advance earlier end.", "time": "O(n + m)", "space": "O(n + m)",
             "code": """def interval_intersection(first, second):
    i = j = 0
    out = []
    while i < len(first) and j < len(second):
        lo = max(first[i][0], second[j][0])
        hi = min(first[i][1], second[j][1])
        if lo <= hi:
            out.append([lo, hi])
        if first[i][1] < second[j][1]:
            i += 1
        else:
            j += 1
    return out"""},
        ],
        "key_insight": "The interval ending first can't intersect anything further in the other list.",
        "edge_cases": ["One list empty", "Single-point intersections"],
    },
    {
        "id": "INT-007", "title": "Common Free Time", "difficulty": "Hard",
        "pattern": "Intervals", "also": ["K-way Merge"], "data_structure": "Array",
        "prerequisites": ["INT-001"], "minutes": 30,
        "outcome": "Flatten, sort and merge all busy intervals, then report the gaps.",
        "source": "Classic (LeetCode 759 - Employee Free Time)",
        "description": "Each employee has a sorted list of busy intervals. Return the finite intervals during which ALL "
                       "employees are free, sorted.",
        "io": "Input: schedule (list of lists of [start, end]). Output: list of [start, end].",
        "constraints": "1 <= employees <= 50",
        "hints": ["Free time for everyone = gaps between merged busy intervals of everyone."],
        "function": "employee_free_time",
        "signature": "def employee_free_time(schedule: list[list[list[int]]]) -> list[list[int]]:",
        "tests": [[[[[[1, 2], [5, 6]], [[1, 3]], [[4, 10]]]], [[3, 4]]], [[[[[1, 3], [6, 7]], [[2, 4]], [[2, 5], [9, 12]]]], [[5, 6], [7, 9]]]],
        "approaches": [
            {"name": "Flatten + sort + gaps", "idea": "Track the furthest end seen.", "time": "O(N log N)", "space": "O(N)",
             "code": """def employee_free_time(schedule):
    busy = sorted(iv for emp in schedule for iv in emp)
    out = []
    end = busy[0][1]
    for s, e in busy[1:]:
        if s > end:
            out.append([end, s])
        end = max(end, e)
    return out"""},
            {"name": "Heap k-way merge", "idea": "Process intervals in order without full sort.", "time": "O(N log k)", "space": "O(k)"},
        ],
        "key_insight": "Complement of a union of intervals = gaps after merging.",
        "edge_cases": ["No common free time"],
    },
    {
        "id": "INT-008", "title": "Calendar Without Double Booking", "difficulty": "Medium",
        "pattern": "Intervals", "also": ["Design", "Binary Search"], "data_structure": "Sorted List",
        "prerequisites": ["INT-004", "BSR-002"], "minutes": 25, "kind": "design",
        "outcome": "Keep intervals sorted and check only the neighbours of the insertion point.",
        "source": "Classic (LeetCode 729 - My Calendar I)",
        "description": "Design MyCalendar: book(start, end) books the half-open interval [start, end) and returns True "
                       "unless it overlaps an existing booking (then returns False and doesn't book).",
        "io": "Class MyCalendar with book(start, end) -> bool.",
        "constraints": "up to 1000 calls",
        "hints": ["Two intervals [s1, e1) and [s2, e2) overlap iff s1 < e2 and s2 < e1.",
                  "With a sorted list, only the neighbours around bisect position can overlap."],
        "function": "MyCalendar",
        "signature": "class MyCalendar:\n    def __init__(self):\n    def book(self, start: int, end: int) -> bool:",
        "tests": [[["MyCalendar", "book", "book", "book"], [[], [10, 20], [15, 25], [20, 30]], [None, True, False, True]]],
        "approaches": [
            {"name": "Check all bookings", "idea": "O(n) per booking.", "time": "O(n) per call", "space": "O(n)"},
            {"name": "Sorted starts + bisect", "idea": "Check neighbours only.", "time": "O(log n) search (+ O(n) insert)", "space": "O(n)",
             "code": """from bisect import bisect_right

class MyCalendar:
    def __init__(self):
        self.starts, self.ends = [], []

    def book(self, start, end):
        i = bisect_right(self.starts, start)
        if i > 0 and self.ends[i - 1] > start:
            return False
        if i < len(self.starts) and self.starts[i] < end:
            return False
        self.starts.insert(i, start)
        self.ends.insert(i, end)
        return True"""},
        ],
        "key_insight": "Overlap test: s1 < e2 and s2 < e1.",
        "edge_cases": ["Touching intervals are allowed (half-open)"],
    },
    {
        "id": "INT-009", "title": "Remove Covered Intervals", "difficulty": "Medium",
        "pattern": "Intervals", "also": ["Sorting"], "data_structure": "Array",
        "prerequisites": ["INT-001"], "minutes": 20,
        "outcome": "Sort by start asc, end desc so covering intervals come first.",
        "source": "Classic (LeetCode 1288)",
        "description": "Remove every interval covered by another ([a, b] is covered by [c, d] if c <= a and b <= d). "
                       "Return the number remaining.",
        "io": "Input: intervals. Output: int.",
        "constraints": "1 <= n <= 1000; intervals distinct",
        "hints": ["Sort by (start, -end). Then an interval is covered iff its end <= max end seen so far."],
        "function": "remove_covered_intervals",
        "signature": "def remove_covered_intervals(intervals: list[list[int]]) -> int:",
        "tests": [[[[[1, 4], [3, 6], [2, 8]]], 2], [[[[1, 4], [2, 3]]], 1], [[[[1, 2], [1, 4], [3, 4]]], 1]],
        "approaches": [
            {"name": "Sort with tie-break + max end", "idea": "Equal starts: longer first.", "time": "O(n log n)", "space": "O(1)",
             "code": """def remove_covered_intervals(intervals):
    intervals.sort(key=lambda x: (x[0], -x[1]))
    count = max_end = 0
    for _, end in intervals:
        if end > max_end:
            count += 1
            max_end = end
    return count"""},
        ],
        "key_insight": "Tie-breaking in the sort key often removes special cases.",
        "edge_cases": ["Same start"],
    },
    {
        "id": "INT-010", "title": "Car Pooling Capacity", "difficulty": "Medium",
        "pattern": "Difference Array", "also": ["Intervals"], "data_structure": "Array",
        "prerequisites": ["ARR-009"], "minutes": 20,
        "outcome": "Use a sweep/difference array to track load over positions.",
        "source": "Classic (LeetCode 1094)",
        "description": "trips[i] = [passengers, from, to]. The car drives east only and has `capacity` seats. Return True "
                       "if all trips can be served (passengers leave at `to`).",
        "io": "Input: trips, capacity. Output: bool.",
        "constraints": "1 <= trips <= 1000; 0 <= from < to <= 1000",
        "hints": ["+passengers at from, -passengers at to; running sum must never exceed capacity."],
        "function": "car_pooling",
        "signature": "def car_pooling(trips: list[list[int]], capacity: int) -> bool:",
        "tests": [[[[[2, 1, 5], [3, 3, 7]], 4], False], [[[[2, 1, 5], [3, 3, 7]], 5], True], [[[[2, 1, 5], [3, 5, 7]], 3], True]],
        "approaches": [
            {"name": "Difference array over positions", "idea": "Prefix sum gives load.", "time": "O(n + max_pos)", "space": "O(max_pos)",
             "code": """def car_pooling(trips, capacity):
    diff = [0] * 1001
    for p, start, end in trips:
        diff[start] += p
        diff[end] -= p
    load = 0
    for d in diff:
        load += d
        if load > capacity:
            return False
    return True"""},
            {"name": "Sorted events", "idea": "Sweep over (position, delta) events.", "time": "O(n log n)", "space": "O(n)"},
        ],
        "key_insight": "Range additions + max check → difference array / sweep line.",
        "edge_cases": ["Drop-off and pick-up at the same point"],
    },
    {
        "id": "INT-011", "title": "Smallest Interval Containing Each Query", "difficulty": "Hard",
        "pattern": "Intervals", "also": ["Heap / Top-K", "Sorting"], "data_structure": "Heap",
        "prerequisites": ["INT-005", "HEP-010"], "minutes": 40,
        "outcome": "Offline queries: sort queries and intervals, add intervals as they start, evict expired ones.",
        "source": "Classic (LeetCode 1851)",
        "description": "For each query q, return the size (right - left + 1) of the smallest interval containing q, or -1.",
        "io": "Input: intervals, queries (list[int]). Output: list[int] in original query order.",
        "constraints": "1 <= n, q <= 10^5",
        "hints": ["Process queries in increasing order (remember original indices).",
                  "Push intervals with left <= q into a heap keyed by size; pop those with right < q."],
        "function": "min_interval",
        "signature": "def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:",
        "tests": [[[[[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]], [3, 3, 1, 4]], [[[[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]], [2, -1, 4, 6]]],
        "approaches": [
            {"name": "Check every interval per query", "idea": "Direct.", "time": "O(n·q)", "space": "O(1)"},
            {"name": "Offline sweep + heap", "idea": "Sorted queries, heap of (size, right).", "time": "O((n + q) log n)", "space": "O(n)",
             "code": """import heapq

def min_interval(intervals, queries):
    intervals.sort()
    ans = {}
    heap, i = [], 0
    for q in sorted(set(queries)):
        while i < len(intervals) and intervals[i][0] <= q:
            l, r = intervals[i]
            heapq.heappush(heap, (r - l + 1, r))
            i += 1
        while heap and heap[0][1] < q:
            heapq.heappop(heap)
        ans[q] = heap[0][0] if heap else -1
    return [ans[q] for q in queries]"""},
        ],
        "key_insight": "Answering queries in sorted order (offline) turns them into a sweep.",
        "edge_cases": ["Query outside all intervals", "Duplicate queries"],
    },
]
