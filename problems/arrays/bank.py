"""Arrays: prefix sums, Kadane, difference arrays, in-place manipulation, matrices."""

PROBLEMS = [
    {
        "id": "ARR-001", "title": "Range Sum Queries", "difficulty": "Easy",
        "pattern": "Prefix Sum", "data_structure": "Array",
        "prerequisites": ["Arrays", "Loops"], "minutes": 15,
        "outcome": "Learn to pre-compute cumulative sums so every range query costs O(1).",
        "source": "Classic (similar to LeetCode 303 - Range Sum Query Immutable)",
        "description": "You are given an integer array `nums` and a list of queries. Each query is a pair `[l, r]` "
                       "asking for the sum of `nums[l..r]` (both ends inclusive). Answer every query and return the "
                       "answers in order.",
        "io": "Input: nums (list[int]), queries (list of [l, r]). Output: list[int] — one sum per query.",
        "constraints": "1 <= len(nums) <= 10^5; 1 <= len(queries) <= 10^5; 0 <= l <= r < len(nums); -10^4 <= nums[i] <= 10^4",
        "hints": [
            "With 10^5 queries of up to 10^5 elements each, summing every query directly is 10^10 operations.",
            "What if you knew the sum of every prefix nums[0..i]? How does sum(l..r) relate to two prefixes?",
            "Use prefix[i] = sum of the first i elements (prefix[0] = 0). Then sum(l..r) = prefix[r+1] - prefix[l].",
        ],
        "function": "range_sum",
        "signature": "def range_sum(nums: list[int], queries: list[list[int]]) -> list[int]:",
        "tests": [
            [[[-2, 0, 3, -5, 2, -1], [[0, 2], [2, 5], [0, 5]]], [1, -1, -3]],
            [[[5], [[0, 0]]], [5]],
            [[[1, 2, 3, 4], [[1, 1], [0, 3], [1, 2]]], [2, 10, 5]],
        ],
        "approaches": [
            {"name": "Brute force", "idea": "Sum the slice for every query.",
             "time": "O(n·q)", "space": "O(1)",
             "code": """def range_sum(nums, queries):
    return [sum(nums[l:r + 1]) for l, r in queries]"""},
            {"name": "Prefix sums", "idea": "Pre-compute prefix[i+1] = prefix[i] + nums[i]; each query is a subtraction.",
             "time": "O(n + q)", "space": "O(n)",
             "code": """def range_sum(nums, queries):
    prefix = [0] * (len(nums) + 1)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
    return [prefix[r + 1] - prefix[l] for l, r in queries]"""},
        ],
        "comparison": "Brute force re-adds the same elements across overlapping queries. Prefix sums pay O(n) once so "
                      "every later query is O(1). The trade-off is O(n) extra memory. Recognise it when you see "
                      "*many* range-sum queries on a *static* array (if the array changes, you need a Fenwick/segment tree).",
        "key_insight": "sum(l..r) = prefix[r+1] - prefix[l]: a range is the difference of two prefixes.",
        "edge_cases": ["Single-element range", "Range covering the whole array", "Negative numbers"],
    },
    {
        "id": "ARR-002", "title": "Maximum Subarray Sum", "difficulty": "Medium",
        "pattern": "Kadane", "also": ["1D DP"], "data_structure": "Array",
        "prerequisites": ["Arrays", "Prefix Sum"], "minutes": 20,
        "outcome": "Understand Kadane's algorithm as a 1D DP: best sum ending at each index.",
        "source": "Classic (LeetCode 53 - Maximum Subarray)",
        "description": "Given an integer array `nums`, find the contiguous, non-empty subarray with the largest sum "
                       "and return that sum.",
        "io": "Input: nums (list[int]). Output: int — the maximum subarray sum.",
        "constraints": "1 <= len(nums) <= 10^5; -10^4 <= nums[i] <= 10^4",
        "hints": [
            "Think about the best subarray that ENDS at index i. What are its only two options?",
            "Either it is just nums[i], or it extends the best subarray ending at i-1.",
            "best_end_here = max(nums[i], best_end_here + nums[i]); track the global maximum.",
        ],
        "function": "max_subarray",
        "signature": "def max_subarray(nums: list[int]) -> int:",
        "tests": [
            [[[-2, 1, -3, 4, -1, 2, 1, -5, 4]], 6],
            [[[1]], 1],
            [[[5, 4, -1, 7, 8]], 23],
            [[[-3, -2, -5]], -2],
        ],
        "approaches": [
            {"name": "Brute force", "idea": "Try every start, extend to every end while keeping a running sum.",
             "time": "O(n²)", "space": "O(1)",
             "code": """def max_subarray(nums):
    best = nums[0]
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            best = max(best, total)
    return best"""},
            {"name": "Divide and conquer", "idea": "Best subarray is in the left half, right half, or crosses the middle.",
             "time": "O(n log n)", "space": "O(log n)"},
            {"name": "Kadane's algorithm", "idea": "Keep the best sum ending at the current index; drop a negative prefix.",
             "time": "O(n)", "space": "O(1)",
             "code": """def max_subarray(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)   # extend or restart
        best = max(best, cur)
    return best"""},
        ],
        "comparison": "Brute force recomputes overlapping sums. Kadane observes that a negative running prefix can "
                      "never help any future subarray, so we restart. Divide and conquer is a good exercise but slower. "
                      "Clue: 'contiguous subarray' + 'maximum sum' + negatives allowed.",
        "key_insight": "If the running sum becomes worse than starting fresh, start fresh.",
        "edge_cases": ["All negative numbers (answer is the largest element)", "Single element"],
    },
    {
        "id": "ARR-003", "title": "Product of Array Except Self", "difficulty": "Medium",
        "pattern": "Prefix Sum", "data_structure": "Array",
        "prerequisites": ["Prefix Sum"], "minutes": 20,
        "outcome": "Generalise prefix sums to prefix/suffix products and combine left and right information.",
        "source": "Classic (LeetCode 238)",
        "description": "Given an integer array `nums`, return an array `answer` where `answer[i]` is the product of all "
                       "elements of `nums` except `nums[i]`. You must not use division, and it must run in O(n).",
        "io": "Input: nums (list[int]). Output: list[int].",
        "constraints": "2 <= len(nums) <= 10^5; -30 <= nums[i] <= 30; products fit in a 32-bit integer",
        "hints": [
            "answer[i] = (product of everything left of i) × (product of everything right of i).",
            "Compute left products in one pass, right products in a second pass from the end.",
            "You can store left products in the output array and multiply by a running right product.",
        ],
        "function": "product_except_self",
        "signature": "def product_except_self(nums: list[int]) -> list[int]:",
        "tests": [
            [[[1, 2, 3, 4]], [24, 12, 8, 6]],
            [[[-1, 1, 0, -3, 3]], [0, 0, 9, 0, 0]],
            [[[2, 3]], [3, 2]],
        ],
        "approaches": [
            {"name": "Brute force", "idea": "For each i multiply all other elements.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Division", "idea": "Total product / nums[i] — forbidden, and breaks with zeros.",
             "time": "O(n)", "space": "O(1)"},
            {"name": "Prefix × suffix products", "idea": "Left pass stores prefix products; right pass multiplies suffix products.",
             "time": "O(n)", "space": "O(1) extra (output excluded)",
             "code": """def product_except_self(nums):
    n = len(nums)
    ans = [1] * n
    left = 1
    for i in range(n):
        ans[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        ans[i] *= right
        right *= nums[i]
    return ans"""},
        ],
        "comparison": "Division fails on zeros and is disallowed. Prefix/suffix decomposition is the general idea: "
                      "'everything except i' = 'everything before i' combined with 'everything after i'.",
        "key_insight": "Split 'all except i' into a left part and a right part, each computable incrementally.",
        "edge_cases": ["One zero", "Two or more zeros", "Negative numbers"],
    },
    {
        "id": "ARR-004", "title": "Best Time to Buy and Sell Stock", "difficulty": "Easy",
        "pattern": "Kadane", "also": ["Greedy"], "data_structure": "Array",
        "prerequisites": ["Arrays"], "minutes": 15,
        "outcome": "Track the best value seen so far to answer 'best pair i < j' questions in one pass.",
        "source": "Classic (LeetCode 121)",
        "description": "`prices[i]` is a stock's price on day i. Choose one day to buy and a LATER day to sell to "
                       "maximise profit. Return the maximum profit, or 0 if no profit is possible.",
        "io": "Input: prices (list[int]). Output: int.",
        "constraints": "1 <= len(prices) <= 10^5; 0 <= prices[i] <= 10^4",
        "hints": [
            "For a fixed selling day j, which buying day is best?",
            "The best buying day is the minimum price before j. Keep it as you scan.",
        ],
        "function": "max_profit",
        "signature": "def max_profit(prices: list[int]) -> int:",
        "tests": [
            [[[7, 1, 5, 3, 6, 4]], 5],
            [[[7, 6, 4, 3, 1]], 0],
            [[[2, 4, 1]], 2],
            [[[3]], 0],
        ],
        "approaches": [
            {"name": "Brute force", "idea": "Try every (buy, sell) pair.", "time": "O(n²)", "space": "O(1)",
             "code": """def max_profit(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best"""},
            {"name": "Running minimum", "idea": "Scan once, remembering the cheapest price so far.",
             "time": "O(n)", "space": "O(1)",
             "code": """def max_profit(prices):
    lowest = float('inf')
    best = 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best"""},
        ],
        "comparison": "For each sell day, brute force re-scans all earlier days; but only the minimum of them matters. "
                      "Recognise this pattern whenever you need the best pair with i < j: carry the best 'partner' "
                      "forward.",
        "key_insight": "For a pair (i < j), fix j and keep the best i seen so far.",
        "edge_cases": ["Strictly decreasing prices -> 0", "Single day"],
    },
    {
        "id": "ARR-005", "title": "Count Subarrays With Sum K", "difficulty": "Medium",
        "pattern": "Prefix Sum", "also": ["Hashing"], "data_structure": "HashMap",
        "prerequisites": ["Prefix Sum", "HashMap"], "minutes": 25,
        "outcome": "Combine prefix sums with a hash map to count subarrays when negatives break sliding windows.",
        "source": "Classic (LeetCode 560 - Subarray Sum Equals K)",
        "description": "Given an integer array `nums` (which may contain negative numbers) and an integer `k`, "
                       "return how many contiguous subarrays sum exactly to `k`.",
        "io": "Input: nums (list[int]), k (int). Output: int — the count.",
        "constraints": "1 <= len(nums) <= 2·10^4; -1000 <= nums[i] <= 1000; -10^7 <= k <= 10^7",
        "hints": [
            "Why can't a sliding window work here? (Hint: negatives.)",
            "sum(i..j) = prefix[j] - prefix[i-1]. You want prefix[j] - k to have appeared before.",
            "Store counts of prefix sums seen so far in a dictionary, starting with {0: 1}.",
        ],
        "function": "subarray_sum",
        "signature": "def subarray_sum(nums: list[int], k: int) -> int:",
        "tests": [
            [[[1, 1, 1], 2], 2],
            [[[1, 2, 3], 3], 2],
            [[[1, -1, 0], 0], 3],
            [[[3, 4, 7, 2, -3, 1, 4, 2], 7], 4],
        ],
        "approaches": [
            {"name": "Brute force", "idea": "Every start, extend end with a running sum.", "time": "O(n²)", "space": "O(1)",
             "code": """def subarray_sum(nums, k):
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total == k:
                count += 1
    return count"""},
            {"name": "Prefix sum + hash map", "idea": "Count earlier prefixes equal to current_prefix - k.",
             "time": "O(n)", "space": "O(n)",
             "code": """from collections import defaultdict

def subarray_sum(nums, k):
    seen = defaultdict(int)
    seen[0] = 1            # empty prefix
    prefix = count = 0
    for x in nums:
        prefix += x
        count += seen[prefix - k]
        seen[prefix] += 1
    return count"""},
        ],
        "comparison": "A sliding window needs monotonic window sums (all positives). With negatives, expanding may "
                      "decrease the sum, so window logic breaks. Prefix sums turn 'subarray sum = k' into 'pair of "
                      "prefixes differing by k' — a Two Sum on prefixes.",
        "key_insight": "Subarray sum problems with negatives → prefix sum + hash map (Two Sum on prefixes).",
        "edge_cases": ["k = 0", "Negative numbers", "Whole array sums to k (needs {0: 1})"],
    },
    {
        "id": "ARR-006", "title": "Move Zeroes to End", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["Arrays"], "minutes": 10,
        "outcome": "Use a write pointer to compact elements in place while preserving order.",
        "source": "Classic (LeetCode 283)",
        "description": "Move all zeros in `nums` to the end while keeping the relative order of the non-zero "
                       "elements. Modify the list in place; do not return anything.",
        "io": "Input: nums (list[int]), modified in place. Output: None (the test checks nums).",
        "constraints": "1 <= len(nums) <= 10^4",
        "hints": [
            "Keep a pointer `write` to where the next non-zero element should go.",
            "Swap each non-zero element into position `write` and advance it.",
        ],
        "function": "move_zeroes", "inplace": True,
        "signature": "def move_zeroes(nums: list[int]) -> None:",
        "tests": [
            [[[0, 1, 0, 3, 12]], [1, 3, 12, 0, 0]],
            [[[0]], [0]],
            [[[1, 2, 3]], [1, 2, 3]],
            [[[0, 0, 1]], [1, 0, 0]],
        ],
        "approaches": [
            {"name": "Extra list", "idea": "Collect non-zeros, then pad zeros.", "time": "O(n)", "space": "O(n)"},
            {"name": "Write pointer (swap)", "idea": "Swap each non-zero to the write position.",
             "time": "O(n)", "space": "O(1)",
             "code": """def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1"""},
        ],
        "comparison": "Both are O(n); the write-pointer version meets the in-place requirement. This read/write "
                      "pointer idea is the same one used in 'remove duplicates' and 'remove element'.",
        "key_insight": "Read pointer scans everything; write pointer marks the boundary of the 'kept' region.",
        "edge_cases": ["No zeros", "All zeros"],
    },
    {
        "id": "ARR-007", "title": "Rotate Array Right by K", "difficulty": "Medium",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["Arrays", "Modular arithmetic"], "minutes": 20,
        "outcome": "Learn the triple-reversal trick and why k must be reduced modulo n.",
        "source": "Classic (LeetCode 189)",
        "description": "Rotate `nums` to the right by `k` steps in place. One step moves the last element to the "
                       "front.",
        "io": "Input: nums (list[int]) modified in place, k (int). Output: None.",
        "constraints": "1 <= len(nums) <= 10^5; 0 <= k <= 10^5",
        "hints": [
            "Rotating by n does nothing — use k % n.",
            "After rotation, the last k elements come first. Can reversals achieve that?",
            "Reverse the whole array, then reverse the first k, then the rest.",
        ],
        "function": "rotate", "inplace": True,
        "signature": "def rotate(nums: list[int], k: int) -> None:",
        "tests": [
            [[[1, 2, 3, 4, 5, 6, 7], 3], [5, 6, 7, 1, 2, 3, 4]],
            [[[-1, -100, 3, 99], 2], [3, 99, -1, -100]],
            [[[1, 2], 5], [2, 1]],
            [[[1], 0], [1]],
        ],
        "approaches": [
            {"name": "Rotate one step k times", "idea": "Pop last, insert at front.", "time": "O(n·k)", "space": "O(1)"},
            {"name": "Extra array", "idea": "Place nums[i] at (i + k) % n.", "time": "O(n)", "space": "O(n)"},
            {"name": "Triple reversal", "idea": "reverse(all), reverse(0..k-1), reverse(k..n-1).",
             "time": "O(n)", "space": "O(1)",
             "code": """def rotate(nums, k):
    n = len(nums)
    k %= n

    def reverse(lo, hi):
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)"""},
        ],
        "comparison": "Step-by-step is too slow for large k. The extra array is simplest but uses O(n) memory. "
                      "Reversal works because reversing the whole array puts the last k block first (but backwards); "
                      "reversing each block fixes the internal order.",
        "key_insight": "Rotation = moving a suffix block to the front; reversals swap blocks in O(1) space.",
        "edge_cases": ["k > n", "k = 0", "Single element"],
    },
    {
        "id": "ARR-008", "title": "Find Pivot Index", "difficulty": "Easy",
        "pattern": "Prefix Sum", "data_structure": "Array",
        "prerequisites": ["Prefix Sum"], "minutes": 15,
        "outcome": "Use total sum and a running left sum to get the right sum without a second array.",
        "source": "Classic (LeetCode 724)",
        "description": "Return the leftmost index `i` where the sum of elements strictly to the left of `i` equals "
                       "the sum of elements strictly to the right. Return -1 if no such index exists.",
        "io": "Input: nums (list[int]). Output: int index or -1.",
        "constraints": "1 <= len(nums) <= 10^4; -1000 <= nums[i] <= 1000",
        "hints": ["right_sum = total - left_sum - nums[i]."],
        "function": "pivot_index",
        "signature": "def pivot_index(nums: list[int]) -> int:",
        "tests": [
            [[[1, 7, 3, 6, 5, 6]], 3],
            [[[1, 2, 3]], -1],
            [[[2, 1, -1]], 0],
        ],
        "approaches": [
            {"name": "Recompute sums per index", "idea": "sum(left) and sum(right) for every i.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Total + running left sum", "idea": "Right sum is derived from total.", "time": "O(n)", "space": "O(1)",
             "code": """def pivot_index(nums):
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1"""},
        ],
        "comparison": "Knowing the total turns 'sum of the right side' into arithmetic, so one pass suffices.",
        "key_insight": "right = total - left - current.",
        "edge_cases": ["Pivot at index 0 (left sum is 0)", "Negative numbers"],
    },
    {
        "id": "ARR-009", "title": "Flight Booking Totals", "difficulty": "Medium",
        "pattern": "Difference Array", "data_structure": "Array",
        "prerequisites": ["Prefix Sum"], "minutes": 20,
        "outcome": "Apply range updates in O(1) each using a difference array, then rebuild with a prefix sum.",
        "source": "Classic (LeetCode 1109 - Corporate Flight Bookings)",
        "description": "There are `n` flights labelled 1..n. Each booking `[first, last, seats]` reserves `seats` "
                       "seats on every flight from `first` to `last` inclusive. Return a list of length n with the "
                       "total seats reserved on each flight.",
        "io": "Input: bookings (list of [first, last, seats]), n (int). Output: list[int] of length n.",
        "constraints": "1 <= n <= 2·10^4; 1 <= len(bookings) <= 2·10^4; 1 <= first <= last <= n",
        "hints": [
            "Adding seats to every flight in a range for each booking can be 4·10^8 operations.",
            "Mark only where a range starts (+seats) and where it stops (-seats after last).",
            "A prefix sum over those marks reconstructs the totals.",
        ],
        "function": "flight_bookings",
        "signature": "def flight_bookings(bookings: list[list[int]], n: int) -> list[int]:",
        "tests": [
            [[[[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5], [10, 55, 45, 25, 25]],
            [[[[1, 2, 10], [2, 2, 15]], 2], [10, 25]],
            [[[[1, 1, 5]], 1], [5]],
        ],
        "approaches": [
            {"name": "Apply each range", "idea": "Loop over every flight in every booking.", "time": "O(n·b)", "space": "O(n)"},
            {"name": "Difference array", "idea": "diff[first] += s; diff[last+1] -= s; then prefix sum.",
             "time": "O(n + b)", "space": "O(n)",
             "code": """def flight_bookings(bookings, n):
    diff = [0] * (n + 1)
    for first, last, seats in bookings:
        diff[first - 1] += seats
        diff[last] -= seats
    out, running = [], 0
    for i in range(n):
        running += diff[i]
        out.append(running)
    return out"""},
        ],
        "comparison": "Difference arrays are the inverse of prefix sums: many range updates + one final read. "
                      "Clue: 'add value to every element in [l, r]' many times, then query once.",
        "key_insight": "A range update touches only its two boundaries in the difference array.",
        "edge_cases": ["Range ending at n (diff needs n+1 slots)", "Single flight"],
    },
    {
        "id": "ARR-010", "title": "Maximum Product Subarray", "difficulty": "Medium",
        "pattern": "Kadane", "also": ["1D DP"], "data_structure": "Array",
        "prerequisites": ["Kadane"], "minutes": 25,
        "outcome": "Extend Kadane by tracking both a max and a min because a negative flips them.",
        "source": "Classic (LeetCode 152)",
        "description": "Find the contiguous non-empty subarray of `nums` with the largest product and return the product.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= len(nums) <= 2·10^4; -10 <= nums[i] <= 10",
        "hints": [
            "Why does plain Kadane fail? A very negative product can become very positive.",
            "Track the maximum AND minimum product ending at each index.",
            "When nums[i] < 0, the old min times nums[i] may become the new max.",
        ],
        "function": "max_product",
        "signature": "def max_product(nums: list[int]) -> int:",
        "tests": [
            [[[2, 3, -2, 4]], 6],
            [[[-2, 0, -1]], 0],
            [[[-2, 3, -4]], 24],
            [[[-2]], -2],
        ],
        "approaches": [
            {"name": "Brute force", "idea": "All subarrays with running product.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Kadane with max & min", "idea": "Carry both extremes ending here.", "time": "O(n)", "space": "O(1)",
             "code": """def max_product(nums):
    best = hi = lo = nums[0]
    for x in nums[1:]:
        candidates = (x, hi * x, lo * x)
        hi, lo = max(candidates), min(candidates)
        best = max(best, hi)
    return best"""},
        ],
        "comparison": "The state 'best product ending here' is not enough, because multiplication by a negative "
                      "reverses order. Adding the min restores optimal substructure.",
        "key_insight": "When an operation can flip sign, track both the max and the min.",
        "edge_cases": ["Zeros reset products", "Single negative number", "Even count of negatives"],
    },
    {
        "id": "ARR-011", "title": "Spiral Matrix Order", "difficulty": "Medium",
        "pattern": "Matrix Traversal", "data_structure": "2D Array",
        "prerequisites": ["2D arrays"], "minutes": 20,
        "outcome": "Traverse a matrix layer by layer using four shrinking boundaries.",
        "source": "Classic (LeetCode 54)",
        "description": "Return all elements of an m × n matrix in clockwise spiral order, starting from the top-left.",
        "io": "Input: matrix (list[list[int]]). Output: list[int].",
        "constraints": "1 <= m, n <= 10",
        "hints": [
            "Keep top, bottom, left, right boundaries.",
            "Traverse right, down, left, up; shrink the corresponding boundary after each side.",
            "Check the boundaries again before the left and up passes (single row/column).",
        ],
        "function": "spiral_order",
        "signature": "def spiral_order(matrix: list[list[int]]) -> list[int]:",
        "tests": [
            [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [1, 2, 3, 6, 9, 8, 7, 4, 5]],
            [[[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]], [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]],
            [[[[1], [2], [3]]], [1, 2, 3]],
        ],
        "approaches": [
            {"name": "Boundary shrinking", "idea": "Four boundaries; walk each side then shrink.", "time": "O(m·n)", "space": "O(1) extra",
             "code": """def spiral_order(matrix):
    out = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            out.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            out.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                out.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                out.append(matrix[r][left])
            left += 1
    return out"""},
        ],
        "key_insight": "Model the traversal with boundaries rather than a visited matrix.",
        "edge_cases": ["Single row", "Single column", "Non-square matrices"],
    },
    {
        "id": "ARR-012", "title": "Rotate Square Matrix 90 Degrees", "difficulty": "Medium",
        "pattern": "Matrix Traversal", "data_structure": "2D Array",
        "prerequisites": ["2D arrays"], "minutes": 20,
        "outcome": "Decompose a rotation into transpose + reverse rows.",
        "source": "Classic (LeetCode 48 - Rotate Image)",
        "description": "Rotate an n × n matrix 90 degrees clockwise in place.",
        "io": "Input: matrix (list[list[int]]) modified in place. Output: None.",
        "constraints": "1 <= n <= 20",
        "hints": [
            "Where does element (r, c) end up after a clockwise rotation?",
            "(r, c) -> (c, n-1-r). Transposing gives (c, r); reversing each row then gives (c, n-1-r).",
        ],
        "function": "rotate_image", "inplace": True,
        "signature": "def rotate_image(matrix: list[list[int]]) -> None:",
        "tests": [
            [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]],
            [[[[1]]], [[1]]],
            [[[[1, 2], [3, 4]]], [[3, 1], [4, 2]]],
        ],
        "approaches": [
            {"name": "Copy into new matrix", "idea": "new[c][n-1-r] = old[r][c].", "time": "O(n²)", "space": "O(n²)"},
            {"name": "Transpose + reverse rows", "idea": "Two in-place steps compose the rotation.", "time": "O(n²)", "space": "O(1)",
             "code": """def rotate_image(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()"""},
        ],
        "key_insight": "Complex transformations are often compositions of simple ones.",
        "edge_cases": ["1 × 1 matrix"],
    },
    {
        "id": "ARR-013", "title": "Set Matrix Zeroes", "difficulty": "Medium",
        "pattern": "Matrix Traversal", "data_structure": "2D Array",
        "prerequisites": ["2D arrays", "HashSet"], "minutes": 25,
        "outcome": "Reuse the input as storage (first row/col as markers) to reach O(1) extra space.",
        "source": "Classic (LeetCode 73)",
        "description": "If an element of an m × n matrix is 0, set its entire row and column to 0. Do it in place.",
        "io": "Input: matrix modified in place. Output: None.",
        "constraints": "1 <= m, n <= 200",
        "hints": [
            "Why can't you zero rows immediately while scanning? (New zeros pollute later decisions.)",
            "First record which rows and columns to clear (two sets), then clear.",
            "For O(1) space, use the first row and column as the record — remember whether they themselves had zeros.",
        ],
        "function": "set_zeroes", "inplace": True,
        "signature": "def set_zeroes(matrix: list[list[int]]) -> None:",
        "tests": [
            [[[[1, 1, 1], [1, 0, 1], [1, 1, 1]]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]]],
            [[[[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]], [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]],
            [[[[1]]], [[1]]],
        ],
        "approaches": [
            {"name": "Row/column sets", "idea": "Record zero rows and columns, then clear.", "time": "O(m·n)", "space": "O(m + n)",
             "code": """def set_zeroes(matrix):
    rows, cols = set(), set()
    for r, row in enumerate(matrix):
        for c, v in enumerate(row):
            if v == 0:
                rows.add(r)
                cols.add(c)
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            if r in rows or c in cols:
                matrix[r][c] = 0"""},
            {"name": "First row/col as markers", "idea": "Store flags in row 0 / col 0; handle them last.",
             "time": "O(m·n)", "space": "O(1)",
             "code": """def set_zeroes(matrix):
    m, n = len(matrix), len(matrix[0])
    first_row = any(matrix[0][c] == 0 for c in range(n))
    first_col = any(matrix[r][0] == 0 for r in range(m))
    for r in range(1, m):
        for c in range(1, n):
            if matrix[r][c] == 0:
                matrix[r][0] = matrix[0][c] = 0
    for r in range(1, m):
        for c in range(1, n):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if first_row:
        for c in range(n):
            matrix[0][c] = 0
    if first_col:
        for r in range(m):
            matrix[r][0] = 0"""},
        ],
        "comparison": "The sets version is clear and usually acceptable. The marker version trades readability for "
                      "O(1) space — a common interview follow-up.",
        "key_insight": "Separate 'decide' from 'modify' so modifications don't corrupt decisions.",
        "edge_cases": ["Zero in first row/column", "No zeros"],
    },
    {
        "id": "ARR-014", "title": "Majority Element", "difficulty": "Easy",
        "pattern": "Hashing", "also": ["Frequency Counting", "Greedy"], "data_structure": "Array",
        "prerequisites": ["HashMap"], "minutes": 15,
        "outcome": "Compare counting with Boyer–Moore voting and understand why cancellation works.",
        "source": "Classic (LeetCode 169)",
        "description": "Return the element that appears more than ⌊n/2⌋ times in `nums`. Such an element is "
                       "guaranteed to exist.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 5·10^4",
        "hints": [
            "Counting with a dictionary is O(n) time and space. Can you do O(1) space?",
            "Pair up each majority element with a different element and cancel them. What survives?",
        ],
        "function": "majority_element",
        "signature": "def majority_element(nums: list[int]) -> int:",
        "tests": [
            [[[3, 2, 3]], 3],
            [[[2, 2, 1, 1, 1, 2, 2]], 2],
            [[[1]], 1],
        ],
        "approaches": [
            {"name": "Sort", "idea": "The middle element after sorting is the majority.", "time": "O(n log n)", "space": "O(1)"},
            {"name": "Counter", "idea": "Count frequencies and pick the largest.", "time": "O(n)", "space": "O(n)",
             "code": """from collections import Counter

def majority_element(nums):
    return Counter(nums).most_common(1)[0][0]"""},
            {"name": "Boyer–Moore voting", "idea": "Candidate + count; different elements cancel.", "time": "O(n)", "space": "O(1)",
             "code": """def majority_element(nums):
    candidate, count = None, 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate"""},
        ],
        "comparison": "Sorting works because the majority occupies the middle. Counting is the default hashing "
                      "approach. Boyer–Moore exploits the > n/2 guarantee: each cancellation removes at most one "
                      "majority element, so it can never be fully cancelled.",
        "key_insight": "A guaranteed majority survives pairwise cancellation.",
        "edge_cases": ["Single element"],
    },
]
