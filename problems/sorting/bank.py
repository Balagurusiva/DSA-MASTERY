"""Sorting: implementing sorts, custom ordering, counting/bucket ideas, sort-then-scan."""

PROBLEMS = [
    {
        "id": "SRT-001", "title": "Implement Merge Sort", "difficulty": "Medium",
        "pattern": "Divide and Conquer", "also": ["Sorting"], "data_structure": "Array",
        "prerequisites": ["Recursion"], "minutes": 25,
        "outcome": "Implement a stable O(n log n) sort and understand its recurrence T(n) = 2T(n/2) + O(n).",
        "source": "Classic (LeetCode 912 - Sort an Array)",
        "description": "Sort `nums` in ascending order WITHOUT using built-in sort functions, in O(n log n).",
        "io": "Input: nums (list[int]). Output: new sorted list[int].",
        "constraints": "1 <= n <= 5·10^4",
        "hints": ["Split in half, sort each half recursively, merge two sorted lists with two pointers."],
        "function": "sort_array",
        "signature": "def sort_array(nums: list[int]) -> list[int]:",
        "tests": [[[[5, 2, 3, 1]], [1, 2, 3, 5]], [[[5, 1, 1, 2, 0, 0]], [0, 0, 1, 1, 2, 5]], [[[1]], [1]], [[[4, -1, 3, -2]], [-2, -1, 3, 4]]],
        "approaches": [
            {"name": "Insertion sort", "idea": "Insert each element into the sorted prefix.", "time": "O(n²)", "space": "O(1)",
             "code": """def sort_array(nums):
    nums = nums[:]
    for i in range(1, len(nums)):
        key, j = nums[i], i - 1
        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key
    return nums"""},
            {"name": "Merge sort", "idea": "Divide, recurse, merge.", "time": "O(n log n)", "space": "O(n)",
             "code": """def sort_array(nums):
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) // 2
    left, right = sort_array(nums[:mid]), sort_array(nums[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out"""},
        ],
        "comparison": "Insertion sort is great for tiny or nearly-sorted inputs. Merge sort guarantees O(n log n) "
                      "and is stable; quicksort is in-place on average but O(n²) worst case without randomisation.",
        "key_insight": "log n levels of halving × O(n) merge work per level.",
        "edge_cases": ["Duplicates", "Negative numbers", "Single element"],
    },
    {
        "id": "SRT-002", "title": "Kth Largest Element (Quickselect)", "difficulty": "Medium",
        "pattern": "Divide and Conquer", "also": ["Heap / Top-K", "Sorting"], "data_structure": "Array",
        "prerequisites": ["Partitioning"], "minutes": 30,
        "outcome": "Use partitioning to find an order statistic in O(n) average time.",
        "source": "Classic (LeetCode 215)",
        "description": "Return the k-th largest element of `nums` (in sorted order, not the k-th distinct).",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= k <= n <= 10^5",
        "hints": ["Sorting is O(n log n). A min-heap of size k is O(n log k).",
                  "Quickselect: partition around a pivot and recurse only into the side containing the answer."],
        "function": "find_kth_largest",
        "signature": "def find_kth_largest(nums: list[int], k: int) -> int:",
        "tests": [[[[3, 2, 1, 5, 6, 4], 2], 5], [[[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], 4], [[[1], 1], 1]],
        "approaches": [
            {"name": "Sort", "idea": "sorted(nums)[-k].", "time": "O(n log n)", "space": "O(n)"},
            {"name": "Min-heap of size k", "idea": "Keep the k largest; the root is the answer.", "time": "O(n log k)", "space": "O(k)",
             "code": """import heapq

def find_kth_largest(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]"""},
            {"name": "Quickselect (3-way, random pivot)", "idea": "Partition; recurse into one side only.", "time": "O(n) average, O(n²) worst", "space": "O(n)",
             "code": """import random

def find_kth_largest(nums, k):
    pivot = random.choice(nums)
    bigger = [x for x in nums if x > pivot]
    equal = [x for x in nums if x == pivot]
    smaller = [x for x in nums if x < pivot]
    if k <= len(bigger):
        return find_kth_largest(bigger, k)
    if k <= len(bigger) + len(equal):
        return pivot
    return find_kth_largest(smaller, k - len(bigger) - len(equal))"""},
        ],
        "comparison": "Heap is safest for streams and worst-case guarantees. Quickselect is fastest on average because "
                      "it recurses into ONE side: n + n/2 + n/4 + ... = 2n.",
        "key_insight": "You don't need full order to find one rank.",
        "edge_cases": ["Duplicates", "k = 1 or k = n"],
    },
    {
        "id": "SRT-003", "title": "Largest Number From Digits", "difficulty": "Medium",
        "pattern": "Sorting", "also": ["Greedy"], "data_structure": "Array",
        "prerequisites": ["Sorting with key"], "minutes": 25,
        "outcome": "Design a custom comparator and prove it is a valid ordering.",
        "source": "Classic (LeetCode 179)",
        "description": "Arrange the non-negative integers `nums` to form the largest possible number and return it as a string.",
        "io": "Input: nums (list[int]). Output: str.",
        "constraints": "1 <= n <= 100; 0 <= nums[i] <= 10^9",
        "hints": ["Compare a and b by which concatenation is larger: a+b vs b+a.",
                  "Use functools.cmp_to_key. Handle the all-zeros case."],
        "function": "largest_number",
        "signature": "def largest_number(nums: list[int]) -> str:",
        "tests": [[[[10, 2]], "210"], [[[3, 30, 34, 5, 9]], "9534330"], [[[0, 0]], "0"], [[[1]], "1"]],
        "approaches": [
            {"name": "Custom comparator", "idea": "a before b iff a+b > b+a.", "time": "O(n log n · L)", "space": "O(n)",
             "code": """from functools import cmp_to_key

def largest_number(nums):
    strs = [str(x) for x in nums]

    def cmp(a, b):
        if a + b > b + a:
            return -1
        if a + b < b + a:
            return 1
        return 0

    strs.sort(key=cmp_to_key(cmp))
    result = ''.join(strs)
    return '0' if result[0] == '0' else result"""},
        ],
        "key_insight": "When the natural order is wrong, define order by the objective itself.",
        "edge_cases": ["All zeros", "Prefix relations like 3 vs 30"],
    },
    {
        "id": "SRT-004", "title": "Sort Characters by Frequency", "difficulty": "Medium",
        "pattern": "Sorting", "also": ["Frequency Counting"], "data_structure": "HashMap",
        "prerequisites": ["Counter"], "minutes": 15,
        "outcome": "Sort by a computed key (frequency) and rebuild output.",
        "source": "Classic (LeetCode 451)",
        "description": "Rearrange `s` so characters appear in decreasing order of frequency. Characters with equal "
                       "frequency must appear in order of first appearance in `s` (for a deterministic answer).",
        "io": "Input: s (str). Output: str.",
        "constraints": "1 <= len(s) <= 5·10^5",
        "hints": ["Counter preserves first-insertion order, and Python's sort is stable."],
        "function": "frequency_sort",
        "signature": "def frequency_sort(s: str) -> str:",
        "tests": [[["tree"], "eetr"], [["cccaaa"], "cccaaa"], [["Aabb"], "bbAa"]],
        "approaches": [
            {"name": "Count + stable sort", "idea": "Sort distinct characters by -count.", "time": "O(n + k log k)", "space": "O(n)",
             "code": """from collections import Counter

def frequency_sort(s):
    counts = Counter(s)
    order = sorted(counts, key=lambda ch: -counts[ch])
    return ''.join(ch * counts[ch] for ch in order)"""},
        ],
        "key_insight": "Stable sorting lets you layer ordering rules.",
        "edge_cases": ["Case sensitivity", "Ties"],
    },
    {
        "id": "SRT-005", "title": "Count Inversions", "difficulty": "Hard",
        "pattern": "Divide and Conquer", "data_structure": "Array",
        "prerequisites": ["SRT-001"], "minutes": 35,
        "outcome": "Piggy-back extra counting on merge sort's merge step.",
        "source": "Classic (inversion count; related to LeetCode 493)",
        "description": "An inversion is a pair (i, j) with i < j and nums[i] > nums[j]. Return the number of inversions.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["During merge, when you take right[j] before left[i], it is smaller than ALL remaining left elements."],
        "function": "count_inversions",
        "signature": "def count_inversions(nums: list[int]) -> int:",
        "tests": [[[[2, 4, 1, 3, 5]], 3], [[[1, 2, 3]], 0], [[[3, 2, 1]], 3], [[[1, 1, 1]], 0], [[[5, 4, 3, 2, 1]], 10]],
        "approaches": [
            {"name": "All pairs", "idea": "Check every i < j.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Merge sort counting", "idea": "Add len(left) - i whenever a right element is placed first.", "time": "O(n log n)", "space": "O(n)",
             "code": """def count_inversions(nums):
    def sort(arr):
        if len(arr) <= 1:
            return arr, 0
        mid = len(arr) // 2
        left, a = sort(arr[:mid])
        right, b = sort(arr[mid:])
        merged, i, j, cnt = [], 0, 0, a + b
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                cnt += len(left) - i
                j += 1
        merged += left[i:] + right[j:]
        return merged, cnt
    return sort(nums)[1]"""},
        ],
        "key_insight": "Sorted halves let you count many pairs in one comparison.",
        "edge_cases": ["Equal elements are not inversions"],
    },
    {
        "id": "SRT-006", "title": "H-Index", "difficulty": "Medium",
        "pattern": "Sorting", "also": ["Frequency Counting"], "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 20,
        "outcome": "Sort then scan with a clear definition; know the counting-sort alternative.",
        "source": "Classic (LeetCode 274)",
        "description": "`citations[i]` is the citation count of paper i. The h-index is the largest h such that at "
                       "least h papers have at least h citations each. Return it.",
        "io": "Input: citations (list[int]). Output: int.",
        "constraints": "1 <= n <= 5000",
        "hints": ["Sort descending. h is the number of positions i where citations[i] >= i + 1."],
        "function": "h_index",
        "signature": "def h_index(citations: list[int]) -> int:",
        "tests": [[[[3, 0, 6, 1, 5]], 3], [[[1, 3, 1]], 1], [[[0]], 0], [[[100]], 1]],
        "approaches": [
            {"name": "Sort descending", "idea": "Count prefix where c >= rank.", "time": "O(n log n)", "space": "O(1)*",
             "code": """def h_index(citations):
    citations = sorted(citations, reverse=True)
    h = 0
    for i, c in enumerate(citations):
        if c >= i + 1:
            h = i + 1
    return h"""},
            {"name": "Counting buckets", "idea": "Clamp counts to n; accumulate from high to low.", "time": "O(n)", "space": "O(n)",
             "code": """def h_index(citations):
    n = len(citations)
    buckets = [0] * (n + 1)
    for c in citations:
        buckets[min(c, n)] += 1
    total = 0
    for h in range(n, -1, -1):
        total += buckets[h]
        if total >= h:
            return h"""},
        ],
        "key_insight": "Values larger than n behave identically — clamp them to get a bounded key range.",
        "edge_cases": ["All zeros", "Single paper"],
    },
    {
        "id": "SRT-007", "title": "Relative Sort Array", "difficulty": "Easy",
        "pattern": "Sorting", "also": ["Frequency Counting"], "data_structure": "HashMap",
        "prerequisites": ["Sorting with key"], "minutes": 15,
        "outcome": "Use a tuple sort key to express a two-level ordering.",
        "source": "Classic (LeetCode 1122)",
        "description": "Sort `arr1` so elements follow the order given in `arr2` (distinct, all present in arr1). "
                       "Elements not in arr2 go at the end in ascending order.",
        "io": "Input: arr1, arr2 (list[int]). Output: list[int].",
        "constraints": "1 <= lengths <= 1000",
        "hints": ["key = (rank in arr2, value) where missing values get rank len(arr2)."],
        "function": "relative_sort_array",
        "signature": "def relative_sort_array(arr1: list[int], arr2: list[int]) -> list[int]:",
        "tests": [[[[2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]], [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]], [[[28, 6, 22, 8, 44, 17], [22, 28, 8, 6]], [22, 28, 8, 6, 17, 44]]],
        "approaches": [
            {"name": "Tuple key", "idea": "Sort by (rank, value).", "time": "O(n log n)", "space": "O(m)",
             "code": """def relative_sort_array(arr1, arr2):
    rank = {v: i for i, v in enumerate(arr2)}
    return sorted(arr1, key=lambda x: (rank.get(x, len(arr2)), x))"""},
        ],
        "key_insight": "Tuple keys sort lexicographically — perfect for multi-level orderings.",
        "edge_cases": ["No extra elements"],
    },
    {
        "id": "SRT-008", "title": "Maximum Gap in Sorted Order", "difficulty": "Hard",
        "pattern": "Sorting", "data_structure": "Array",
        "prerequisites": ["Pigeonhole principle"], "minutes": 40,
        "outcome": "Use bucket sort + the pigeonhole principle to beat the comparison-sort lower bound.",
        "source": "Classic (LeetCode 164)",
        "description": "Return the maximum difference between successive elements in the sorted form of `nums`, in "
                       "linear time. Return 0 if fewer than 2 elements.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^5; 0 <= nums[i] <= 10^9",
        "hints": ["The max gap is at least (max - min) / (n - 1).",
                  "Use buckets of that size: the max gap can't be inside a bucket, only between buckets."],
        "function": "maximum_gap",
        "signature": "def maximum_gap(nums: list[int]) -> int:",
        "tests": [[[[3, 6, 9, 1]], 3], [[[10]], 0], [[[1, 1, 1, 1]], 0], [[[1, 10000000]], 9999999], [[[1, 3, 100]], 97]],
        "approaches": [
            {"name": "Sort", "idea": "Sort then scan neighbours.", "time": "O(n log n)", "space": "O(n)",
             "code": """def maximum_gap(nums):
    nums = sorted(nums)
    return max((b - a for a, b in zip(nums, nums[1:])), default=0)"""},
            {"name": "Buckets (pigeonhole)", "idea": "Track min/max per bucket; compare adjacent non-empty buckets.", "time": "O(n)", "space": "O(n)",
             "code": """def maximum_gap(nums):
    if len(nums) < 2:
        return 0
    lo, hi = min(nums), max(nums)
    if lo == hi:
        return 0
    n = len(nums)
    size = max(1, (hi - lo) // (n - 1))
    count = (hi - lo) // size + 1
    mins = [None] * count
    maxs = [None] * count
    for x in nums:
        b = (x - lo) // size
        mins[b] = x if mins[b] is None else min(mins[b], x)
        maxs[b] = x if maxs[b] is None else max(maxs[b], x)
    best, prev = 0, maxs[0]
    for b in range(1, count):
        if mins[b] is not None:
            best = max(best, mins[b] - prev)
            prev = maxs[b]
    return best"""},
        ],
        "comparison": "Comparison sorts can't beat O(n log n), but bucketing by value can when you only need "
                      "partial order information.",
        "key_insight": "Pigeonhole: n numbers in n-1 gaps of average size ⇒ the max gap spans buckets.",
        "edge_cases": ["All equal", "Two elements"],
    },
    {
        "id": "SRT-009", "title": "Minimum Absolute Difference Pairs", "difficulty": "Easy",
        "pattern": "Sorting", "data_structure": "Array",
        "prerequisites": ["Sorting"], "minutes": 10,
        "outcome": "After sorting, the closest pairs are always adjacent.",
        "source": "Classic (LeetCode 1200)",
        "description": "Given distinct integers `arr`, return all pairs [a, b] (a < b) with the minimum absolute "
                       "difference, in ascending order.",
        "io": "Input: arr (list[int]). Output: list of pairs.",
        "constraints": "2 <= n <= 10^5",
        "hints": ["Why only adjacent elements after sorting?"],
        "function": "minimum_abs_difference",
        "signature": "def minimum_abs_difference(arr: list[int]) -> list[list[int]]:",
        "tests": [[[[4, 2, 1, 3]], [[1, 2], [2, 3], [3, 4]]], [[[1, 3, 6, 10, 15]], [[1, 3]]], [[[3, 8, -10, 23, 19, -4, -14, 27]], [[-14, -10], [19, 23], [23, 27]]]],
        "approaches": [
            {"name": "Sort + adjacent scan", "idea": "Two passes over neighbours.", "time": "O(n log n)", "space": "O(n)",
             "code": """def minimum_abs_difference(arr):
    arr = sorted(arr)
    best = min(b - a for a, b in zip(arr, arr[1:]))
    return [[a, b] for a, b in zip(arr, arr[1:]) if b - a == best]"""},
        ],
        "key_insight": "Sorting turns 'closest pair' from O(n²) into a neighbour scan.",
        "edge_cases": ["Negative numbers"],
    },
    {
        "id": "SRT-010", "title": "Sort by Increasing Frequency", "difficulty": "Easy",
        "pattern": "Sorting", "also": ["Frequency Counting"], "data_structure": "HashMap",
        "prerequisites": ["SRT-007"], "minutes": 10,
        "outcome": "Combine ascending and descending criteria in a single key.",
        "source": "Classic (LeetCode 1636)",
        "description": "Sort `nums` by increasing frequency. If frequencies tie, sort those values in DECREASING order.",
        "io": "Input: nums (list[int]). Output: list[int].",
        "constraints": "1 <= n <= 100",
        "hints": ["key = (count, -value)."],
        "function": "frequency_sort_numbers",
        "signature": "def frequency_sort_numbers(nums: list[int]) -> list[int]:",
        "tests": [[[[1, 1, 2, 2, 2, 3]], [3, 1, 1, 2, 2, 2]], [[[2, 3, 1, 3, 2]], [1, 3, 3, 2, 2]], [[[-1, 1, -6, 4, 5, -6, 1, 4, 1]], [5, -1, 4, 4, -6, -6, 1, 1, 1]]],
        "approaches": [
            {"name": "Tuple key", "idea": "Negate to reverse one criterion.", "time": "O(n log n)", "space": "O(n)",
             "code": """from collections import Counter

def frequency_sort_numbers(nums):
    c = Counter(nums)
    return sorted(nums, key=lambda x: (c[x], -x))"""},
        ],
        "key_insight": "Negating a numeric key flips its direction inside a tuple.",
        "edge_cases": ["Negative numbers"],
    },
    {
        "id": "SRT-011", "title": "Car Fleets", "difficulty": "Medium",
        "pattern": "Sorting", "also": ["Monotonic Stack"], "data_structure": "Stack",
        "prerequisites": ["Sorting", "Stack"], "minutes": 25,
        "outcome": "Sort by position and reason about arrival times to merge groups.",
        "source": "Classic (LeetCode 853)",
        "description": "Cars at `position[i]` with `speed[i]` drive toward `target`. A faster car that catches a slower "
                       "one ahead must slow down and they form a fleet. Return the number of fleets arriving at target.",
        "io": "Input: target (int), position (list[int]), speed (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^5; positions distinct",
        "hints": ["Process cars from closest to target to farthest.",
                  "A car joins the fleet ahead if its arrival time is <= that fleet's arrival time."],
        "function": "car_fleet",
        "signature": "def car_fleet(target: int, position: list[int], speed: list[int]) -> int:",
        "tests": [[[12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]], 3], [[10, [3], [3]], 1], [[100, [0, 2, 4], [4, 2, 1]], 1]],
        "approaches": [
            {"name": "Sort by position + arrival times", "idea": "Count times that exceed the current fleet's time.", "time": "O(n log n)", "space": "O(n)",
             "code": """def car_fleet(target, position, speed):
    cars = sorted(zip(position, speed), reverse=True)
    fleets = 0
    slowest = 0.0
    for pos, spd in cars:
        t = (target - pos) / spd
        if t > slowest:
            fleets += 1
            slowest = t
    return fleets"""},
        ],
        "key_insight": "Sorting by position makes 'who can catch whom' a one-directional scan.",
        "edge_cases": ["Single car", "Equal arrival times merge"],
    },
]
