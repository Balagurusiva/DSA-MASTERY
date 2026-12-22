"""Binary search: classic search, boundary search, rotated arrays, binary search on the answer."""

PROBLEMS = [
    {
        "id": "BSR-001", "title": "Binary Search", "difficulty": "Easy",
        "pattern": "Binary Search", "data_structure": "Array",
        "prerequisites": ["Arrays"], "minutes": 10,
        "outcome": "Write a bug-free binary search with a clear loop invariant.",
        "source": "Classic (LeetCode 704)",
        "description": "`nums` is sorted ascending with distinct values. Return the index of `target`, or -1.",
        "io": "Input: nums (list[int]), target (int). Output: int.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Invariant: if target exists, it is inside [lo, hi]. Loop while lo <= hi."],
        "function": "search",
        "signature": "def search(nums: list[int], target: int) -> int:",
        "tests": [[[[-1, 0, 3, 5, 9, 12], 9], 4], [[[-1, 0, 3, 5, 9, 12], 2], -1], [[[5], 5], 0], [[[1, 3], 3], 1]],
        "approaches": [
            {"name": "Linear scan", "idea": "Ignores sortedness.", "time": "O(n)", "space": "O(1)"},
            {"name": "Binary search", "idea": "Halve the candidate range each step.", "time": "O(log n)", "space": "O(1)",
             "code": """def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1"""},
        ],
        "key_insight": "Every comparison discards half of the remaining candidates.",
        "edge_cases": ["Single element", "Target smaller/larger than all"],
    },
    {
        "id": "BSR-002", "title": "Search Insert Position", "difficulty": "Easy",
        "pattern": "Binary Search", "data_structure": "Array",
        "prerequisites": ["BSR-001"], "minutes": 10,
        "outcome": "Learn the lower-bound template: first index with nums[i] >= target.",
        "source": "Classic (LeetCode 35)",
        "description": "`nums` is sorted with distinct values. Return the index of `target` if found, otherwise the "
                       "index where it would be inserted to keep the order.",
        "io": "Input: nums (list[int]), target (int). Output: int.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["You want the first index whose value is >= target.", "Use lo, hi = 0, n and loop while lo < hi."],
        "function": "search_insert",
        "signature": "def search_insert(nums: list[int], target: int) -> int:",
        "tests": [[[[1, 3, 5, 6], 5], 2], [[[1, 3, 5, 6], 2], 1], [[[1, 3, 5, 6], 7], 4], [[[1, 3, 5, 6], 0], 0]],
        "approaches": [
            {"name": "Lower bound", "idea": "Half-open [lo, hi) search for first >= target.", "time": "O(log n)", "space": "O(1)",
             "code": """def search_insert(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo"""},
            {"name": "bisect", "idea": "bisect_left is exactly lower bound.", "time": "O(log n)", "space": "O(1)",
             "code": """from bisect import bisect_left

def search_insert(nums, target):
    return bisect_left(nums, target)"""},
        ],
        "key_insight": "Most binary searches are 'find the first index where a condition becomes true'.",
        "edge_cases": ["Insert at 0", "Insert at n"],
    },
    {
        "id": "BSR-003", "title": "First and Last Position of Target", "difficulty": "Medium",
        "pattern": "Binary Search", "data_structure": "Array",
        "prerequisites": ["BSR-002"], "minutes": 20,
        "outcome": "Use lower_bound(target) and lower_bound(target + 1) to find ranges.",
        "source": "Classic (LeetCode 34)",
        "description": "`nums` is sorted (duplicates allowed). Return `[first, last]` positions of `target`, or `[-1, -1]`. "
                       "Must be O(log n).",
        "io": "Input: nums (list[int]), target (int). Output: [first, last].",
        "constraints": "0 <= n <= 10^5",
        "hints": ["first = lower_bound(target). last = lower_bound(target + 1) - 1 (for integers)."],
        "function": "search_range",
        "signature": "def search_range(nums: list[int], target: int) -> list[int]:",
        "tests": [[[[5, 7, 7, 8, 8, 10], 8], [3, 4]], [[[5, 7, 7, 8, 8, 10], 6], [-1, -1]], [[[], 0], [-1, -1]], [[[2, 2], 2], [0, 1]]],
        "approaches": [
            {"name": "Find one + expand", "idea": "Binary search then scan outward — O(n) worst case.", "time": "O(n)", "space": "O(1)"},
            {"name": "Two lower bounds", "idea": "Boundaries of the equal block.", "time": "O(log n)", "space": "O(1)",
             "code": """def search_range(nums, target):
    def lower(x):
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo
    first = lower(target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    return [first, lower(target + 1) - 1]"""},
        ],
        "comparison": "Expanding from one match degrades to O(n) when all elements equal the target. Boundary searches "
                      "stay O(log n).",
        "key_insight": "Search for boundaries, not for elements.",
        "edge_cases": ["Empty array", "All elements equal target"],
    },
    {
        "id": "BSR-004", "title": "Search in Rotated Sorted Array", "difficulty": "Medium",
        "pattern": "Binary Search", "data_structure": "Array",
        "prerequisites": ["BSR-001"], "minutes": 25,
        "outcome": "Identify which half is sorted and whether the target lies inside it.",
        "source": "Classic (LeetCode 33)",
        "description": "A sorted array of distinct values was rotated at an unknown pivot (e.g. [4,5,6,7,0,1,2]). "
                       "Return the index of `target` or -1 in O(log n).",
        "io": "Input: nums (list[int]), target (int). Output: int.",
        "constraints": "1 <= n <= 5000; distinct values",
        "hints": [
            "At any mid, at least one half [lo..mid] or [mid..hi] is sorted. How can you tell which?",
            "If the target is within the sorted half's range, search there; otherwise search the other half.",
        ],
        "function": "search_rotated",
        "signature": "def search_rotated(nums: list[int], target: int) -> int:",
        "tests": [[[[4, 5, 6, 7, 0, 1, 2], 0], 4], [[[4, 5, 6, 7, 0, 1, 2], 3], -1], [[[1], 0], -1], [[[3, 1], 1], 1], [[[5, 1, 3], 5], 0]],
        "approaches": [
            {"name": "Find pivot, then binary search", "idea": "Two binary searches.", "time": "O(log n)", "space": "O(1)"},
            {"name": "One-pass modified binary search", "idea": "Decide using the sorted half.", "time": "O(log n)", "space": "O(1)",
             "code": """def search_rotated(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:            # left half sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                # right half sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1"""},
        ],
        "key_insight": "Binary search needs a way to discard half — sortedness of *one* half is enough.",
        "edge_cases": ["No rotation", "Two elements", "Target at the pivot"],
    },
    {
        "id": "BSR-005", "title": "Minimum in Rotated Sorted Array", "difficulty": "Medium",
        "pattern": "Binary Search", "data_structure": "Array",
        "prerequisites": ["BSR-004"], "minutes": 20,
        "outcome": "Binary search on a predicate (nums[i] <= nums[-1]) instead of a target value.",
        "source": "Classic (LeetCode 153)",
        "description": "Return the minimum element of a rotated sorted array of distinct values in O(log n).",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 5000",
        "hints": ["Compare nums[mid] with nums[hi]. If nums[mid] > nums[hi], the minimum is to the right of mid."],
        "function": "find_min",
        "signature": "def find_min(nums: list[int]) -> int:",
        "tests": [[[[3, 4, 5, 1, 2]], 1], [[[4, 5, 6, 7, 0, 1, 2]], 0], [[[11, 13, 15, 17]], 11], [[[2, 1]], 1]],
        "approaches": [
            {"name": "Compare with right end", "idea": "Shrink toward the rotation point.", "time": "O(log n)", "space": "O(1)",
             "code": """def find_min(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]"""},
        ],
        "key_insight": "The predicate 'nums[i] <= nums[-1]' is False...False True...True — find the first True.",
        "edge_cases": ["Not rotated", "Two elements"],
    },
    {
        "id": "BSR-006", "title": "Integer Square Root", "difficulty": "Easy",
        "pattern": "Binary Search on Answer", "data_structure": "None",
        "prerequisites": ["BSR-002"], "minutes": 15,
        "outcome": "Binary search over a numeric answer range instead of an array.",
        "source": "Classic (LeetCode 69 - Sqrt(x))",
        "description": "Return ⌊√x⌋ for a non-negative integer x without using built-in power/sqrt functions.",
        "io": "Input: x (int). Output: int.",
        "constraints": "0 <= x <= 2^31 - 1",
        "hints": ["Find the largest r with r*r <= x. The answer lies in [0, x]."],
        "function": "my_sqrt",
        "signature": "def my_sqrt(x: int) -> int:",
        "tests": [[[4], 2], [[8], 2], [[0], 0], [[1], 1], [[2147395599], 46339]],
        "approaches": [
            {"name": "Linear", "idea": "Increment r until r*r > x.", "time": "O(√x)", "space": "O(1)"},
            {"name": "Binary search on answer", "idea": "Last r with r*r <= x.", "time": "O(log x)", "space": "O(1)",
             "code": """def my_sqrt(x):
    lo, hi = 0, x
    while lo < hi:
        mid = (lo + hi + 1) // 2   # upper mid to avoid infinite loop
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo"""},
        ],
        "key_insight": "When searching for the LAST true, round mid up.",
        "edge_cases": ["x = 0, 1", "Large x"],
    },
    {
        "id": "BSR-007", "title": "Koko Eating Bananas", "difficulty": "Medium",
        "pattern": "Binary Search on Answer", "data_structure": "Array",
        "prerequisites": ["BSR-006"], "minutes": 20,
        "outcome": "Recognise a monotonic feasibility function and binary search the minimum feasible value.",
        "source": "Classic (LeetCode 875)",
        "description": "There are `piles` of bananas. Each hour Koko picks one pile and eats up to `k` bananas from it. "
                       "Return the minimum integer speed `k` so she finishes all piles within `h` hours.",
        "io": "Input: piles (list[int]), h (int). Output: int.",
        "constraints": "1 <= len(piles) <= h <= 10^9; 1 <= piles[i] <= 10^9",
        "hints": [
            "If speed k works, does k+1 also work? (Yes → monotonic.)",
            "Hours needed at speed k = sum(ceil(p / k)). Search k in [1, max(piles)].",
        ],
        "function": "min_eating_speed",
        "signature": "def min_eating_speed(piles: list[int], h: int) -> int:",
        "tests": [[[[3, 6, 7, 11], 8], 4], [[[30, 11, 23, 4, 20], 5], 30], [[[30, 11, 23, 4, 20], 6], 23], [[[1], 1], 1]],
        "approaches": [
            {"name": "Try every speed", "idea": "k = 1, 2, ... until feasible.", "time": "O(n·max)", "space": "O(1)"},
            {"name": "Binary search on speed", "idea": "First k where hours(k) <= h.", "time": "O(n log max)", "space": "O(1)",
             "code": """def min_eating_speed(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        hours = sum((p + mid - 1) // mid for p in piles)
        if hours <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo"""},
        ],
        "comparison": "Clue for 'binary search on answer': 'minimise the maximum'/'minimum speed/capacity such that "
                      "...' + an easy O(n) feasibility check that is monotonic in the answer.",
        "key_insight": "Can't compute the answer directly? Guess it and check — binary search the guess.",
        "edge_cases": ["h == number of piles (k = max)"],
    },
    {
        "id": "BSR-008", "title": "Ship Packages Within D Days", "difficulty": "Medium",
        "pattern": "Binary Search on Answer", "data_structure": "Array",
        "prerequisites": ["BSR-007"], "minutes": 25,
        "outcome": "Choose correct search bounds (max weight .. total weight) and a greedy check.",
        "source": "Classic (LeetCode 1011)",
        "description": "Packages with `weights` must ship in the given order. Each day you load consecutive packages "
                       "up to the ship's capacity. Return the minimum capacity to ship everything within `days` days.",
        "io": "Input: weights (list[int]), days (int). Output: int.",
        "constraints": "1 <= days <= n <= 5·10^4",
        "hints": ["Lower bound: the heaviest package. Upper bound: sum of all weights.",
                  "Feasibility: greedily fill each day; count days needed."],
        "function": "ship_within_days",
        "signature": "def ship_within_days(weights: list[int], days: int) -> int:",
        "tests": [[[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5], 15], [[[3, 2, 2, 4, 1, 4], 3], 6], [[[1, 2, 3, 1, 1], 4], 3]],
        "approaches": [
            {"name": "Binary search + greedy check", "idea": "Smallest capacity where days_needed <= days.", "time": "O(n log Σw)", "space": "O(1)",
             "code": """def ship_within_days(weights, days):
    def days_needed(cap):
        d, load = 1, 0
        for w in weights:
            if load + w > cap:
                d += 1
                load = 0
            load += w
        return d

    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if days_needed(mid) <= days:
            hi = mid
        else:
            lo = mid + 1
    return lo"""},
        ],
        "key_insight": "Feasibility check is greedy; optimisation is binary search.",
        "edge_cases": ["days == n", "days == 1"],
    },
    {
        "id": "BSR-009", "title": "Find a Peak Element", "difficulty": "Medium",
        "pattern": "Binary Search", "data_structure": "Array",
        "prerequisites": ["BSR-005"], "minutes": 20,
        "outcome": "Binary search on an unsorted array by following the slope.",
        "source": "Classic (LeetCode 162)",
        "description": "A peak is strictly greater than its neighbours (nums[-1] = nums[n] = -∞). Neighbours are never "
                       "equal. Return the index of any peak in O(log n).",
        "io": "Input: nums (list[int]). Output: index of any peak.",
        "constraints": "1 <= n <= 1000",
        "hints": ["If nums[mid] < nums[mid+1], a peak must exist to the right. Why?"],
        "function": "find_peak_element",
        "check": "def check(args, result, expected):\n    nums = args[0]\n    i = result\n    if not isinstance(i, int) or not 0 <= i < len(nums):\n        return False\n    left = nums[i - 1] if i > 0 else float('-inf')\n    right = nums[i + 1] if i + 1 < len(nums) else float('-inf')\n    return nums[i] > left and nums[i] > right",
        "signature": "def find_peak_element(nums: list[int]) -> int:",
        "tests": [[[[1, 2, 3, 1]], 2], [[[1, 2, 1, 3, 5, 6, 4]], 5], [[[1]], 0], [[[3, 2, 1]], 0]],
        "approaches": [
            {"name": "Linear scan", "idea": "First i with nums[i] > nums[i+1].", "time": "O(n)", "space": "O(1)"},
            {"name": "Binary search on slope", "idea": "Move toward the rising side.", "time": "O(log n)", "space": "O(1)",
             "code": """def find_peak_element(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo"""},
        ],
        "comparison": "Walking uphill must eventually hit a peak because the boundary is -∞. Binary search needs only "
                      "a rule telling which half certainly contains an answer — not sorted data.",
        "key_insight": "Binary search works whenever you can always discard a half safely.",
        "edge_cases": ["Single element", "Monotonic arrays"],
    },
    {
        "id": "BSR-010", "title": "Search a Sorted 2D Matrix", "difficulty": "Medium",
        "pattern": "Binary Search", "data_structure": "2D Array",
        "prerequisites": ["BSR-001"], "minutes": 15,
        "outcome": "Treat a row-major matrix as a flattened sorted array via index arithmetic.",
        "source": "Classic (LeetCode 74)",
        "description": "Each row of `matrix` is sorted and the first element of each row is greater than the last of "
                       "the previous row. Return True if `target` is in the matrix.",
        "io": "Input: matrix (list[list[int]]), target (int). Output: bool.",
        "constraints": "1 <= m, n <= 100",
        "hints": ["Index k in the flattened array is matrix[k // n][k % n]."],
        "function": "search_matrix",
        "signature": "def search_matrix(matrix: list[list[int]], target: int) -> bool:",
        "tests": [[[[[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3], True], [[[[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13], False], [[[[1]], 1], True]],
        "approaches": [
            {"name": "Virtual flattening", "idea": "Binary search over 0..m*n-1.", "time": "O(log(mn))", "space": "O(1)",
             "code": """def search_matrix(matrix, target):
    m, n = len(matrix), len(matrix[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        val = matrix[mid // n][mid % n]
        if val == target:
            return True
        if val < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False"""},
        ],
        "key_insight": "Index mapping lets you reuse 1D algorithms on 2D data.",
        "edge_cases": ["Single row/column"],
    },
    {
        "id": "BSR-011", "title": "Minimum Days to Make Bouquets", "difficulty": "Medium",
        "pattern": "Binary Search on Answer", "data_structure": "Array",
        "prerequisites": ["BSR-007"], "minutes": 25,
        "outcome": "Practise answer-space binary search with a consecutive-run feasibility check.",
        "source": "Classic (LeetCode 1482)",
        "description": "Flower i blooms on day `bloom_day[i]`. A bouquet needs `k` ADJACENT bloomed flowers. Return the "
                       "minimum day on which you can make `m` bouquets, or -1 if impossible.",
        "io": "Input: bloom_day (list[int]), m (int), k (int). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["If m*k > n it's impossible.", "On day d, count bouquets by scanning runs of bloomed flowers."],
        "function": "min_days",
        "signature": "def min_days(bloom_day: list[int], m: int, k: int) -> int:",
        "tests": [[[[1, 10, 3, 10, 2], 3, 1], 3], [[[1, 10, 3, 10, 2], 3, 2], -1], [[[7, 7, 7, 7, 12, 7, 7], 2, 3], 12]],
        "approaches": [
            {"name": "Binary search on day", "idea": "First day with bouquets(day) >= m.", "time": "O(n log max)", "space": "O(1)",
             "code": """def min_days(bloom_day, m, k):
    if m * k > len(bloom_day):
        return -1

    def bouquets(day):
        count = run = 0
        for b in bloom_day:
            run = run + 1 if b <= day else 0
            if run == k:
                count += 1
                run = 0
        return count

    lo, hi = min(bloom_day), max(bloom_day)
    while lo < hi:
        mid = (lo + hi) // 2
        if bouquets(mid) >= m:
            hi = mid
        else:
            lo = mid + 1
    return lo"""},
        ],
        "key_insight": "Time is a great answer space: more time never makes things worse.",
        "edge_cases": ["Impossible case", "k = 1"],
    },
    {
        "id": "BSR-012", "title": "Split Array Largest Sum", "difficulty": "Hard",
        "pattern": "Binary Search on Answer", "also": ["2D DP"], "data_structure": "Array",
        "prerequisites": ["BSR-008"], "minutes": 35,
        "outcome": "Recognise 'minimise the maximum' as binary search on the answer.",
        "source": "Classic (LeetCode 410)",
        "description": "Split `nums` (non-negative) into `k` non-empty contiguous subarrays so the largest subarray sum "
                       "is minimised. Return that minimised largest sum.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= n <= 1000; 1 <= k <= min(50, n)",
        "hints": ["Same structure as shipping packages: capacity = allowed largest sum, days = k."],
        "function": "split_array",
        "signature": "def split_array(nums: list[int], k: int) -> int:",
        "tests": [[[[7, 2, 5, 10, 8], 2], 18], [[[1, 2, 3, 4, 5], 2], 9], [[[1, 4, 4], 3], 4]],
        "approaches": [
            {"name": "DP over splits", "idea": "dp[i][j] = best for first i elements in j parts.", "time": "O(k·n²)", "space": "O(k·n)"},
            {"name": "Binary search on the answer", "idea": "Smallest cap that needs <= k parts.", "time": "O(n log Σ)", "space": "O(1)",
             "code": """def split_array(nums, k):
    def parts_needed(cap):
        parts, cur = 1, 0
        for x in nums:
            if cur + x > cap:
                parts += 1
                cur = 0
            cur += x
        return parts

    lo, hi = max(nums), sum(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if parts_needed(mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo"""},
        ],
        "comparison": "DP is general but slower. 'Minimise the maximum' + monotonic feasibility → binary search. "
                      "Notice this is the SAME code as BSR-008: recognising that is the real skill.",
        "key_insight": "Different stories, identical structure — learn to see through the story.",
        "edge_cases": ["k == n (answer = max)", "k == 1 (answer = sum)"],
    },
    {
        "id": "BSR-013", "title": "Median of Two Sorted Arrays", "difficulty": "Hard",
        "pattern": "Binary Search", "data_structure": "Array",
        "prerequisites": ["BSR-003"], "minutes": 45,
        "outcome": "Binary search a partition position so the left halves contain exactly half the elements.",
        "source": "Classic (LeetCode 4)",
        "description": "Return the median of two sorted arrays `a` and `b`. Target O(log(min(m, n))).",
        "io": "Input: a, b (list[int]). Output: float.",
        "constraints": "0 <= m, n <= 1000; m + n >= 1",
        "hints": [
            "Merging is O(m + n). Instead, choose how many elements i come from a in the left half; then j = half - i.",
            "A partition is valid when a[i-1] <= b[j] and b[j-1] <= a[i].",
            "Binary search i over the shorter array.",
        ],
        "function": "find_median_sorted_arrays", "compare": "float",
        "signature": "def find_median_sorted_arrays(a: list[int], b: list[int]) -> float:",
        "tests": [[[[1, 3], [2]], 2.0], [[[1, 2], [3, 4]], 2.5], [[[], [1]], 1.0], [[[1, 2, 3, 4, 5], [6, 7, 8]], 4.5]],
        "approaches": [
            {"name": "Merge", "idea": "Merge until the middle.", "time": "O(m + n)", "space": "O(1)"},
            {"name": "Binary search the partition", "idea": "Find i so both left parts precede both right parts.", "time": "O(log min(m, n))", "space": "O(1)",
             "code": """def find_median_sorted_arrays(a, b):
    if len(a) > len(b):
        a, b = b, a
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i
        a_left = a[i - 1] if i > 0 else float('-inf')
        a_right = a[i] if i < m else float('inf')
        b_left = b[j - 1] if j > 0 else float('-inf')
        b_right = b[j] if j < n else float('inf')
        if a_left <= b_right and b_left <= a_right:
            if (m + n) % 2:
                return float(max(a_left, b_left))
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
        if a_left > b_right:
            hi = i - 1
        else:
            lo = i + 1"""},
        ],
        "key_insight": "Binary search a *cut position*, verified by comparing values around the cut.",
        "edge_cases": ["One array empty", "Odd vs even total length"],
    },
]
