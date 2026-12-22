"""Two pointers: converging pointers on sorted data, read/write pointers, partitioning."""

PROBLEMS = [
    {
        "id": "TWP-001", "title": "Pair Sum in Sorted Array", "difficulty": "Medium",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["HSH-001"], "minutes": 15,
        "outcome": "Exploit sorted order: moving one pointer monotonically changes the sum.",
        "source": "Classic (LeetCode 167 - Two Sum II)",
        "description": "`numbers` is sorted in non-decreasing order. Return the 1-based indices `[i, j]` (i < j) of "
                       "two numbers that add up to `target`. Exactly one solution exists. Use O(1) extra space.",
        "io": "Input: numbers (list[int]), target (int). Output: [i, j] 1-based.",
        "constraints": "2 <= len(numbers) <= 3·10^4",
        "hints": [
            "Start with the smallest and largest. If the sum is too small, which pointer should move?",
            "Moving left right increases the sum; moving right left decreases it.",
        ],
        "function": "two_sum_sorted",
        "signature": "def two_sum_sorted(numbers: list[int], target: int) -> list[int]:",
        "tests": [[[[2, 7, 11, 15], 9], [1, 2]], [[[2, 3, 4], 6], [1, 3]], [[[-1, 0], -1], [1, 2]], [[[1, 2, 4, 7, 11, 15], 6], [2, 3]]],
        "approaches": [
            {"name": "Hash map", "idea": "Works but ignores sortedness and uses O(n) space.", "time": "O(n)", "space": "O(n)"},
            {"name": "Binary search partner", "idea": "For each i binary-search target - numbers[i].", "time": "O(n log n)", "space": "O(1)"},
            {"name": "Converging pointers", "idea": "Shrink from the side that must change.", "time": "O(n)", "space": "O(1)",
             "code": """def two_sum_sorted(numbers, target):
    l, r = 0, len(numbers) - 1
    while l < r:
        s = numbers[l] + numbers[r]
        if s == target:
            return [l + 1, r + 1]
        if s < target:
            l += 1
        else:
            r -= 1"""},
        ],
        "comparison": "Why is it safe to discard numbers[l] when the sum is too small? Because even paired with the "
                      "LARGEST remaining value it is too small — so it can't pair with anything. Each move eliminates "
                      "a whole row of candidate pairs, giving O(n).",
        "key_insight": "Sorted input + pair condition → converging pointers; each step proves one element useless.",
        "edge_cases": ["Negative numbers", "Duplicates"],
    },
    {
        "id": "TWP-002", "title": "Three Sum to Zero", "difficulty": "Medium",
        "pattern": "Two Pointers", "also": ["Sorting"], "data_structure": "Array",
        "prerequisites": ["TWP-001", "Sorting"], "minutes": 30,
        "outcome": "Reduce k-sum to (k-1)-sum by fixing one element; handle duplicates carefully.",
        "source": "Classic (LeetCode 15 - 3Sum)",
        "description": "Return all unique triplets `[a, b, c]` from `nums` with a + b + c == 0. The result must not "
                       "contain duplicate triplets. Order of triplets and within triplets does not matter.",
        "io": "Input: nums (list[int]). Output: list of triplets.",
        "constraints": "3 <= len(nums) <= 3000",
        "hints": [
            "Sort first. Fix nums[i]; now you need a pair summing to -nums[i] to its right.",
            "That pair search is Two Sum II with converging pointers.",
            "Skip equal values for i, and after a match skip equal values for both pointers.",
        ],
        "function": "three_sum", "compare": "unordered_nested",
        "signature": "def three_sum(nums: list[int]) -> list[list[int]]:",
        "tests": [[[[-1, 0, 1, 2, -1, -4]], [[-1, -1, 2], [-1, 0, 1]]], [[[0, 1, 1]], []], [[[0, 0, 0, 0]], [[0, 0, 0]]],
                  [[[-2, 0, 1, 1, 2]], [[-2, 0, 2], [-2, 1, 1]]]],
        "approaches": [
            {"name": "Triple loop + set", "idea": "Every triple, dedupe with sorted tuples.", "time": "O(n³)", "space": "O(answer)"},
            {"name": "Fix one + hash set", "idea": "For each i, Two Sum with a set on the rest.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Sort + fix one + two pointers", "idea": "Sorted order makes duplicate skipping trivial.", "time": "O(n²)", "space": "O(1) extra",
             "code": """def three_sum(nums):
    nums.sort()
    out = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        if nums[i] > 0:
            break
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                out.append([nums[i], nums[l], nums[r]])
                l += 1
                r -= 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
    return out"""},
        ],
        "comparison": "O(n²) is optimal-ish here. Sorting costs O(n log n) — dominated — and makes deduplication "
                      "a matter of skipping equal neighbours instead of storing tuples in a set.",
        "key_insight": "k-Sum = fix one element + (k-1)-Sum on the rest.",
        "edge_cases": ["All zeros", "Many duplicates", "No valid triplet"],
    },
    {
        "id": "TWP-003", "title": "Container With Most Water", "difficulty": "Medium",
        "pattern": "Two Pointers", "also": ["Greedy"], "data_structure": "Array",
        "prerequisites": ["TWP-001"], "minutes": 20,
        "outcome": "Prove a greedy pointer move: the shorter wall can never do better.",
        "source": "Classic (LeetCode 11)",
        "description": "`height[i]` is the height of a vertical line at x = i. Choose two lines that, together with "
                       "the x-axis, hold the most water. Return that area: min(h[i], h[j]) × (j - i).",
        "io": "Input: height (list[int]). Output: int.",
        "constraints": "2 <= n <= 10^5",
        "hints": [
            "Start with the widest container. Width can only shrink from here.",
            "Moving the TALLER line inward can never increase area. Why?",
        ],
        "function": "max_area",
        "signature": "def max_area(height: list[int]) -> int:",
        "tests": [[[[1, 8, 6, 2, 5, 4, 8, 3, 7]], 49], [[[1, 1]], 1], [[[4, 3, 2, 1, 4]], 16]],
        "approaches": [
            {"name": "All pairs", "idea": "Try every pair.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Converging pointers", "idea": "Always move the shorter line.", "time": "O(n)", "space": "O(1)",
             "code": """def max_area(height):
    l, r = 0, len(height) - 1
    best = 0
    while l < r:
        best = max(best, min(height[l], height[r]) * (r - l))
        if height[l] < height[r]:
            l += 1
        else:
            r -= 1
    return best"""},
        ],
        "comparison": "Area is limited by the shorter line. Every container using the shorter line with any inner "
                      "partner is narrower and no taller — so the shorter line is 'used up' and can be discarded.",
        "key_insight": "Discard the element that cannot be part of any better answer.",
        "edge_cases": ["Equal heights at both ends"],
    },
    {
        "id": "TWP-004", "title": "Remove Duplicates from Sorted Array", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["ARR-006"], "minutes": 10,
        "outcome": "Use a slow write pointer and a fast read pointer on sorted data.",
        "source": "Classic (LeetCode 26)",
        "description": "`nums` is sorted. Remove duplicates in place so each unique value appears once, keeping order. "
                       "Return the list of the first k unique values (i.e. `nums[:k]`) after your in-place edit.",
        "io": "Input: nums (list[int]). Output: list — nums[:k] after compaction.",
        "constraints": "1 <= len(nums) <= 3·10^4",
        "hints": ["Duplicates are adjacent. Copy a value only when it differs from the last written value."],
        "function": "remove_duplicates",
        "signature": "def remove_duplicates(nums: list[int]) -> list[int]:",
        "tests": [[[[1, 1, 2]], [1, 2]], [[[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]], [0, 1, 2, 3, 4]], [[[1]], [1]]],
        "approaches": [
            {"name": "Read/write pointers", "idea": "write marks the end of the unique prefix.", "time": "O(n)", "space": "O(1)",
             "code": """def remove_duplicates(nums):
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return nums[:write]"""},
        ],
        "key_insight": "Invariant: nums[:write] is always the deduplicated prefix.",
        "edge_cases": ["No duplicates", "All equal"],
    },
    {
        "id": "TWP-005", "title": "Squares of a Sorted Array", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["Arrays"], "minutes": 10,
        "outcome": "Merge from both ends because the largest squares live at the extremes.",
        "source": "Classic (LeetCode 977)",
        "description": "`nums` is sorted (may contain negatives). Return the squares of each number, sorted.",
        "io": "Input: nums (list[int]). Output: list[int].",
        "constraints": "1 <= len(nums) <= 10^4",
        "hints": ["Where is the largest square? At one of the two ends.", "Fill the result from the back."],
        "function": "sorted_squares",
        "signature": "def sorted_squares(nums: list[int]) -> list[int]:",
        "tests": [[[[-4, -1, 0, 3, 10]], [0, 1, 9, 16, 100]], [[[-7, -3, 2, 3, 11]], [4, 9, 9, 49, 121]], [[[-2]], [4]]],
        "approaches": [
            {"name": "Square + sort", "idea": "Simple.", "time": "O(n log n)", "space": "O(n)",
             "code": """def sorted_squares(nums):
    return sorted(x * x for x in nums)"""},
            {"name": "Two pointers from the ends", "idea": "Place the bigger square at the back.", "time": "O(n)", "space": "O(n)",
             "code": """def sorted_squares(nums):
    n = len(nums)
    out = [0] * n
    l, r = 0, n - 1
    for pos in range(n - 1, -1, -1):
        if abs(nums[l]) > abs(nums[r]):
            out[pos] = nums[l] ** 2
            l += 1
        else:
            out[pos] = nums[r] ** 2
            r -= 1
    return out"""},
        ],
        "comparison": "Sorting ignores existing structure. The input is two sorted sequences in disguise (negatives "
                      "reversed, positives), so a merge gives O(n).",
        "key_insight": "Look for hidden sorted sequences you can merge.",
        "edge_cases": ["All negative", "All positive"],
    },
    {
        "id": "TWP-006", "title": "Merge Sorted Array In Place", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["Arrays"], "minutes": 15,
        "outcome": "Fill from the back to avoid overwriting unread data.",
        "source": "Classic (LeetCode 88)",
        "description": "`nums1` has length m + n: its first m elements are sorted and the last n are 0 placeholders. "
                       "`nums2` has n sorted elements. Merge nums2 into nums1 in place so nums1 is sorted.",
        "io": "Input: nums1, m, nums2, n. Output: None (nums1 is checked).",
        "constraints": "0 <= m, n <= 200",
        "hints": ["Merging from the front would overwrite nums1 values.", "The back of nums1 is free space — fill it with the largest first."],
        "function": "merge", "inplace": True,
        "signature": "def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:",
        "tests": [[[[1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3], [1, 2, 2, 3, 5, 6]], [[[1], 1, [], 0], [1]], [[[0], 0, [1], 1], [1]],
                  [[[4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3], [1, 2, 3, 4, 5, 6]]],
        "approaches": [
            {"name": "Copy and sort", "idea": "nums1[m:] = nums2; nums1.sort().", "time": "O((m+n) log(m+n))", "space": "O(1)*"},
            {"name": "Three pointers from the back", "idea": "i, j read; k writes the largest remaining.", "time": "O(m + n)", "space": "O(1)",
             "code": """def merge(nums1, m, nums2, n):
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1"""},
        ],
        "key_insight": "Write into free space first so unread data is never overwritten.",
        "edge_cases": ["m = 0", "n = 0", "All of nums2 smaller"],
    },
    {
        "id": "TWP-007", "title": "Trapping Rain Water", "difficulty": "Hard",
        "pattern": "Two Pointers", "also": ["Prefix Sum", "Monotonic Stack"], "data_structure": "Array",
        "prerequisites": ["Prefix Sum", "TWP-003"], "minutes": 35,
        "outcome": "Move from prefix/suffix max arrays to an O(1)-space two-pointer argument.",
        "source": "Classic (LeetCode 42)",
        "description": "`height[i]` is the height of a bar of width 1. Compute how much rain water is trapped between "
                       "the bars after raining.",
        "io": "Input: height (list[int]). Output: int.",
        "constraints": "1 <= n <= 2·10^4; 0 <= height[i] <= 10^5",
        "hints": [
            "Water above bar i = min(max height to the left, max height to the right) - height[i].",
            "Pre-compute left_max and right_max arrays → O(n) time and space.",
            "With two pointers: the side with the smaller max is already determined — process it.",
        ],
        "function": "trap",
        "signature": "def trap(height: list[int]) -> int:",
        "tests": [[[[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]], 6], [[[4, 2, 0, 3, 2, 5]], 9], [[[1]], 0], [[[3, 0, 3]], 3]],
        "approaches": [
            {"name": "Brute force", "idea": "For each bar scan left and right for maxima.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Prefix/suffix maxima", "idea": "Two arrays of running maxima.", "time": "O(n)", "space": "O(n)",
             "code": """def trap(height):
    n = len(height)
    left = [0] * n
    right = [0] * n
    for i in range(n):
        left[i] = max(height[i], left[i - 1] if i else 0)
    for i in range(n - 1, -1, -1):
        right[i] = max(height[i], right[i + 1] if i < n - 1 else 0)
    return sum(min(left[i], right[i]) - height[i] for i in range(n))"""},
            {"name": "Monotonic stack", "idea": "Pop bars when a taller bar closes a basin; add water layer by layer.", "time": "O(n)", "space": "O(n)"},
            {"name": "Two pointers", "idea": "Advance the side whose running max is smaller.", "time": "O(n)", "space": "O(1)",
             "code": """def trap(height):
    l, r = 0, len(height) - 1
    lmax = rmax = water = 0
    while l < r:
        if height[l] < height[r]:
            lmax = max(lmax, height[l])
            water += lmax - height[l]
            l += 1
        else:
            rmax = max(rmax, height[r])
            water += rmax - height[r]
            r -= 1
    return water"""},
        ],
        "comparison": "All optimal approaches start from the same formula. The two-pointer version works because if "
                      "height[l] < height[r], the right side already holds a wall at least as tall as lmax, so the "
                      "water at l depends only on lmax. Derive the brute-force formula first; optimizations follow.",
        "key_insight": "Write the per-position formula, then find the cheapest way to supply its inputs.",
        "edge_cases": ["Fewer than 3 bars", "Monotonic heights trap nothing"],
    },
    {
        "id": "TWP-008", "title": "Sort Colors (Dutch National Flag)", "difficulty": "Medium",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["ARR-006"], "minutes": 20,
        "outcome": "Maintain three regions with three pointers in a single pass.",
        "source": "Classic (LeetCode 75)",
        "description": "`nums` contains only 0, 1 and 2. Sort it in place in one pass without using a sort function.",
        "io": "Input: nums modified in place. Output: None.",
        "constraints": "1 <= n <= 300",
        "hints": ["Keep regions: [0, low) zeros, [low, mid) ones, (high, end] twos, [mid, high] unknown.",
                  "When you swap with high, do NOT advance mid — the swapped-in value is unexamined."],
        "function": "sort_colors", "inplace": True,
        "signature": "def sort_colors(nums: list[int]) -> None:",
        "tests": [[[[2, 0, 2, 1, 1, 0]], [0, 0, 1, 1, 2, 2]], [[[2, 0, 1]], [0, 1, 2]], [[[0]], [0]], [[[2, 2, 0, 0, 1]], [0, 0, 1, 2, 2]]],
        "approaches": [
            {"name": "Counting sort", "idea": "Count 0s, 1s, 2s and rewrite (two passes).", "time": "O(n)", "space": "O(1)"},
            {"name": "Dutch national flag", "idea": "low/mid/high pointers, one pass.", "time": "O(n)", "space": "O(1)",
             "code": """def sort_colors(nums):
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1"""},
        ],
        "comparison": "Counting is simplest with a small key range. The 3-pointer partition is the same step quicksort "
                      "uses for 3-way partitioning — learn it via its invariant, not by memorising swaps.",
        "key_insight": "Define region invariants first; the code follows from preserving them.",
        "edge_cases": ["Single element", "Already sorted"],
    },
    {
        "id": "TWP-009", "title": "Three Sum Closest", "difficulty": "Medium",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["TWP-002"], "minutes": 20,
        "outcome": "Adapt the 3Sum skeleton to an optimisation objective.",
        "source": "Classic (LeetCode 16)",
        "description": "Return the sum of three integers in `nums` that is closest to `target`. Exactly one answer exists.",
        "io": "Input: nums (list[int]), target (int). Output: int.",
        "constraints": "3 <= n <= 500",
        "hints": ["Same structure as 3Sum; track the best |sum - target|."],
        "function": "three_sum_closest",
        "signature": "def three_sum_closest(nums: list[int], target: int) -> int:",
        "tests": [[[[-1, 2, 1, -4], 1], 2], [[[0, 0, 0], 1], 0], [[[1, 1, 1, 0], 100], 3]],
        "approaches": [
            {"name": "Sort + fix + two pointers", "idea": "Move pointers toward the target.", "time": "O(n²)", "space": "O(1)",
             "code": """def three_sum_closest(nums, target):
    nums.sort()
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if abs(s - target) < abs(best - target):
                best = s
            if s < target:
                l += 1
            elif s > target:
                r -= 1
            else:
                return s
    return best"""},
        ],
        "key_insight": "Pattern skeletons transfer; only the objective changes.",
        "edge_cases": ["Exact match early exit"],
    },
    {
        "id": "TWP-010", "title": "Palindrome With One Deletion", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "String",
        "prerequisites": ["STR-002"], "minutes": 15,
        "outcome": "Branch once at the first mismatch rather than trying every deletion.",
        "source": "Classic (LeetCode 680 - Valid Palindrome II)",
        "description": "Return True if `s` can become a palindrome after deleting at most one character.",
        "io": "Input: s (str). Output: bool.",
        "constraints": "1 <= len(s) <= 10^5",
        "hints": ["At the first mismatch, you must delete either s[l] or s[r]. Check both remaining ranges."],
        "function": "valid_palindrome",
        "signature": "def valid_palindrome(s: str) -> bool:",
        "tests": [[["aba"], True], [["abca"], True], [["abc"], False], [["deeee"], True]],
        "approaches": [
            {"name": "Try every deletion", "idea": "n deletions × O(n) check.", "time": "O(n²)", "space": "O(n)"},
            {"name": "Two pointers + one branch", "idea": "On mismatch test s[l+1..r] or s[l..r-1].", "time": "O(n)", "space": "O(1)",
             "code": """def valid_palindrome(s):
    def is_pal(l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return is_pal(l + 1, r) or is_pal(l, r - 1)
        l += 1
        r -= 1
    return True"""},
        ],
        "key_insight": "Matched outer characters never need deleting; only the first mismatch matters.",
        "edge_cases": ["Already a palindrome"],
    },
    {
        "id": "TWP-011", "title": "Boats to Save People", "difficulty": "Medium",
        "pattern": "Two Pointers", "also": ["Greedy"], "data_structure": "Array",
        "prerequisites": ["Sorting", "TWP-001"], "minutes": 20,
        "outcome": "Combine sorting, greedy pairing and converging pointers.",
        "source": "Classic (LeetCode 881)",
        "description": "Each boat carries at most two people with total weight <= `limit`. Return the minimum number "
                       "of boats to carry everyone in `people` (each person weighs at most `limit`).",
        "io": "Input: people (list[int]), limit (int). Output: int.",
        "constraints": "1 <= n <= 5·10^4",
        "hints": ["The heaviest person must go in some boat. Who is the best partner for them?",
                  "Pair the heaviest with the lightest if possible; otherwise the heaviest goes alone."],
        "function": "num_rescue_boats",
        "signature": "def num_rescue_boats(people: list[int], limit: int) -> int:",
        "tests": [[[[1, 2], 3], 1], [[[3, 2, 2, 1], 3], 3], [[[3, 5, 3, 4], 5], 4], [[[5, 1, 4, 2], 6], 2]],
        "approaches": [
            {"name": "Sort + greedy pointers", "idea": "Heaviest always boards; lightest joins if it fits.", "time": "O(n log n)", "space": "O(1)",
             "code": """def num_rescue_boats(people, limit):
    people.sort()
    l, r = 0, len(people) - 1
    boats = 0
    while l <= r:
        if people[l] + people[r] <= limit:
            l += 1
        r -= 1
        boats += 1
    return boats"""},
        ],
        "comparison": "Exchange argument: if the heaviest can share with anyone, sharing with the lightest is never "
                      "worse, because the lightest is the easiest to fit with everybody else too.",
        "key_insight": "Greedy pairing of extremes, justified by an exchange argument.",
        "edge_cases": ["Everyone needs their own boat"],
    },
    {
        "id": "TWP-012", "title": "Four Sum", "difficulty": "Medium",
        "pattern": "Two Pointers", "data_structure": "Array",
        "prerequisites": ["TWP-002"], "minutes": 30,
        "outcome": "Generalise k-Sum recursively and manage duplicate skipping at every level.",
        "source": "Classic (LeetCode 18)",
        "description": "Return all unique quadruplets from `nums` that sum to `target`. Order does not matter.",
        "io": "Input: nums (list[int]), target (int). Output: list of quadruplets.",
        "constraints": "1 <= n <= 200",
        "hints": ["Fix two elements with two loops (skipping duplicates), then two pointers for the rest."],
        "function": "four_sum", "compare": "unordered_nested",
        "signature": "def four_sum(nums: list[int], target: int) -> list[list[int]]:",
        "tests": [[[[1, 0, -1, 0, -2, 2], 0], [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]], [[[2, 2, 2, 2, 2], 8], [[2, 2, 2, 2]]], [[[1, 2], 3], []]],
        "approaches": [
            {"name": "Recursive k-Sum", "idea": "kSum reduces to 2Sum with pointers.", "time": "O(n³)", "space": "O(n) recursion",
             "code": """def four_sum(nums, target):
    nums.sort()

    def k_sum(start, k, goal):
        res = []
        if k == 2:
            l, r = start, len(nums) - 1
            while l < r:
                s = nums[l] + nums[r]
                if s < goal or (l > start and nums[l] == nums[l - 1]):
                    l += 1
                elif s > goal:
                    r -= 1
                else:
                    res.append([nums[l], nums[r]])
                    l += 1
                    r -= 1
            return res
        for i in range(start, len(nums) - k + 1):
            if i > start and nums[i] == nums[i - 1]:
                continue
            for rest in k_sum(i + 1, k - 1, goal - nums[i]):
                res.append([nums[i]] + rest)
        return res

    return k_sum(0, 4, target)"""},
        ],
        "key_insight": "Write it once for general k; the base case is two pointers.",
        "edge_cases": ["All duplicates", "Fewer than 4 elements"],
    },
]
