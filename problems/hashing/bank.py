"""Hashing: O(1) lookups, frequency maps, canonical keys, prefix + hash."""

PROBLEMS = [
    {
        "id": "HSH-001", "title": "Two Sum", "difficulty": "Easy",
        "pattern": "Hashing", "data_structure": "HashMap",
        "prerequisites": ["Arrays", "HashMap"], "minutes": 15,
        "outcome": "Replace an inner search loop with an O(1) hash lookup of the complement.",
        "source": "Classic (LeetCode 1)",
        "description": "Given `nums` and `target`, return the indices `[i, j]` (i < j) of the two numbers that add up "
                       "to `target`. Exactly one solution exists, and you may not use the same element twice.",
        "io": "Input: nums (list[int]), target (int). Output: [i, j] with i < j.",
        "constraints": "2 <= len(nums) <= 10^4; exactly one valid answer",
        "hints": [
            "For each x, which value would complete the pair?",
            "Can you check 'have I seen target - x before?' in O(1)?",
            "Store value -> index as you go; look up the complement before inserting x.",
        ],
        "function": "two_sum",
        "signature": "def two_sum(nums: list[int], target: int) -> list[int]:",
        "tests": [[[[2, 7, 11, 15], 9], [0, 1]], [[[3, 2, 4], 6], [1, 2]], [[[3, 3], 6], [0, 1]], [[[-1, -2, -3, -4, -5], -8], [2, 4]]],
        "approaches": [
            {"name": "Brute force", "idea": "Check every pair.", "time": "O(n²)", "space": "O(1)",
             "code": """def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]"""},
            {"name": "Sort + two pointers", "idea": "Sort (value, index) pairs and move pointers inward.",
             "time": "O(n log n)", "space": "O(n)",
             "code": """def two_sum(nums, target):
    order = sorted(range(len(nums)), key=lambda i: nums[i])
    l, r = 0, len(nums) - 1
    while l < r:
        s = nums[order[l]] + nums[order[r]]
        if s == target:
            return sorted([order[l], order[r]])
        if s < target:
            l += 1
        else:
            r -= 1"""},
            {"name": "Hash map of complements", "idea": "One pass: look up target - x, then store x.",
             "time": "O(n) average", "space": "O(n)",
             "code": """def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i"""},
        ],
        "comparison": "Brute force asks 'is there a partner?' by scanning — O(n) per element. The hash map answers the "
                      "same question in O(1) average, trading O(n) memory for time. Sorting + two pointers is the "
                      "better choice when the input is already sorted (O(1) extra space) or when you need all pairs "
                      "without indices. Recognise: 'find two elements satisfying a relation' → can I compute the "
                      "partner directly and look it up?",
        "key_insight": "Turn 'search for a partner' into 'look up a computed key'.",
        "edge_cases": ["Duplicate values ([3,3])", "Negative numbers", "Insert after lookup to avoid using x twice"],
    },
    {
        "id": "HSH-002", "title": "Contains Duplicate", "difficulty": "Easy",
        "pattern": "Hashing", "data_structure": "HashSet",
        "prerequisites": ["HashSet"], "minutes": 5,
        "outcome": "Use a set for O(1) membership; compare with sorting.",
        "source": "Classic (LeetCode 217)",
        "description": "Return True if any value appears at least twice in `nums`, otherwise False.",
        "io": "Input: nums (list[int]). Output: bool.",
        "constraints": "1 <= len(nums) <= 10^5",
        "hints": ["Remember what you have seen."],
        "function": "contains_duplicate",
        "signature": "def contains_duplicate(nums: list[int]) -> bool:",
        "tests": [[[[1, 2, 3, 1]], True], [[[1, 2, 3, 4]], False], [[[1]], False]],
        "approaches": [
            {"name": "Sort and compare neighbours", "idea": "Duplicates become adjacent.", "time": "O(n log n)", "space": "O(1)*"},
            {"name": "Hash set", "idea": "Early exit when an element is already in the set.", "time": "O(n)", "space": "O(n)",
             "code": """def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False"""},
        ],
        "key_insight": "Sorting groups equal values; hashing finds them without ordering.",
        "edge_cases": ["Single element"],
    },
    {
        "id": "HSH-003", "title": "Group Anagrams", "difficulty": "Medium",
        "pattern": "Hashing", "data_structure": "HashMap",
        "prerequisites": ["STR-001"], "minutes": 20,
        "outcome": "Design a canonical key so that equivalent items hash to the same bucket.",
        "source": "Classic (LeetCode 49)",
        "description": "Group the strings in `strs` that are anagrams of each other. Return the groups in any order; "
                       "words inside a group can be in any order.",
        "io": "Input: strs (list[str]). Output: list[list[str]].",
        "constraints": "1 <= len(strs) <= 10^4; 0 <= len(strs[i]) <= 100; lowercase letters",
        "hints": ["What do all anagrams have in common that you could use as a dictionary key?",
                  "Sorted letters, or a 26-length count tuple."],
        "function": "group_anagrams", "compare": "unordered_nested",
        "signature": "def group_anagrams(strs: list[str]) -> list[list[str]]:",
        "tests": [[[["eat", "tea", "tan", "ate", "nat", "bat"]], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]],
                  [[[""]], [[""]]], [[["a"]], [["a"]]]],
        "approaches": [
            {"name": "Compare every pair", "idea": "Check anagram-ness pairwise.", "time": "O(n²·k)", "space": "O(n)"},
            {"name": "Sorted-string key", "idea": "key = ''.join(sorted(word)).", "time": "O(n·k log k)", "space": "O(n·k)",
             "code": """from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for w in strs:
        groups[''.join(sorted(w))].append(w)
    return list(groups.values())"""},
            {"name": "Count-tuple key", "idea": "key = tuple of 26 counts.", "time": "O(n·k)", "space": "O(n·k)",
             "code": """from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for w in strs:
        counts = [0] * 26
        for ch in w:
            counts[ord(ch) - 97] += 1
        groups[tuple(counts)].append(w)
    return list(groups.values())"""},
        ],
        "comparison": "Grouping by equivalence = hashing by a canonical form. Sorting the word is easiest; counting is "
                      "linear in word length. Lists are unhashable, so convert to tuple/str.",
        "key_insight": "Equivalence classes → canonical key → dictionary of lists.",
        "edge_cases": ["Empty string", "All words unique"],
    },
    {
        "id": "HSH-004", "title": "Top K Frequent Elements", "difficulty": "Medium",
        "pattern": "Frequency Counting", "also": ["Heap / Top-K", "Hashing"], "data_structure": "HashMap",
        "prerequisites": ["HashMap", "Heap basics"], "minutes": 20,
        "outcome": "Compare sorting, heap and bucket-sort strategies for top-k selection.",
        "source": "Classic (LeetCode 347)",
        "description": "Return the `k` most frequent elements of `nums` in any order. The answer is unique.",
        "io": "Input: nums (list[int]), k (int). Output: list[int] (any order).",
        "constraints": "1 <= len(nums) <= 10^5; k is in [1, number of distinct elements]",
        "hints": ["First count frequencies.", "Frequencies are between 1 and n — can you index buckets by frequency?"],
        "function": "top_k_frequent", "compare": "unordered",
        "signature": "def top_k_frequent(nums: list[int], k: int) -> list[int]:",
        "tests": [[[[1, 1, 1, 2, 2, 3], 2], [1, 2]], [[[1], 1], [1]], [[[4, 4, 5, 5, 5, 6], 1], [5]]],
        "approaches": [
            {"name": "Count + sort", "idea": "Sort distinct values by frequency.", "time": "O(n log n)", "space": "O(n)"},
            {"name": "Count + heap", "idea": "heapq.nlargest(k, counts, key=counts.get).", "time": "O(n log k)", "space": "O(n)",
             "code": """import heapq
from collections import Counter

def top_k_frequent(nums, k):
    counts = Counter(nums)
    return heapq.nlargest(k, counts, key=counts.get)"""},
            {"name": "Bucket sort", "idea": "buckets[f] = values with frequency f; read from high f.", "time": "O(n)", "space": "O(n)",
             "code": """from collections import Counter

def top_k_frequent(nums, k):
    counts = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for val, f in counts.items():
        buckets[f].append(val)
    out = []
    for f in range(len(nums), 0, -1):
        for val in buckets[f]:
            out.append(val)
            if len(out) == k:
                return out
    return out"""},
        ],
        "comparison": "Heap is the general top-k tool (works for streams). Bucket sort wins here because frequency "
                      "is bounded by n — a bounded key range enables linear-time 'sorting'.",
        "key_insight": "Bounded integer keys → buckets instead of comparison sorting.",
        "edge_cases": ["k equals number of distinct values"],
    },
    {
        "id": "HSH-005", "title": "Longest Consecutive Sequence", "difficulty": "Medium",
        "pattern": "Hashing", "data_structure": "HashSet",
        "prerequisites": ["HashSet"], "minutes": 25,
        "outcome": "Use a set and only start counting from sequence starts to achieve O(n).",
        "source": "Classic (LeetCode 128)",
        "description": "Given an unsorted array `nums`, return the length of the longest run of consecutive integers "
                       "(e.g. 1,2,3,4) that can be formed from its values. Must run in O(n).",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "0 <= len(nums) <= 10^5",
        "hints": [
            "Sorting gives O(n log n). For O(n), put everything in a set.",
            "Only start counting at x if x-1 is NOT in the set — x is then the start of a run.",
        ],
        "function": "longest_consecutive",
        "signature": "def longest_consecutive(nums: list[int]) -> int:",
        "tests": [[[[100, 4, 200, 1, 3, 2]], 4], [[[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]], 9], [[[]], 0], [[[1, 2, 0, 1]], 3]],
        "approaches": [
            {"name": "Sort", "idea": "Sort and count runs, skipping duplicates.", "time": "O(n log n)", "space": "O(1)*",
             "code": """def longest_consecutive(nums):
    if not nums:
        return 0
    nums = sorted(set(nums))
    best = run = 1
    for a, b in zip(nums, nums[1:]):
        run = run + 1 if b == a + 1 else 1
        best = max(best, run)
    return best"""},
            {"name": "Set + run starts", "idea": "Expand only from x where x-1 is absent.", "time": "O(n)", "space": "O(n)",
             "code": """def longest_consecutive(nums):
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:
            y = x
            while y + 1 in s:
                y += 1
            best = max(best, y - x + 1)
    return best"""},
        ],
        "comparison": "The while-loop looks nested, but each number is visited by the inner loop at most once overall "
                      "(only from its run's start) — amortised O(n). This 'only start from the beginning' trick is "
                      "the key optimization.",
        "key_insight": "Avoid redundant work by only expanding from canonical starting points.",
        "edge_cases": ["Empty array", "Duplicates", "Negative numbers"],
    },
    {
        "id": "HSH-006", "title": "Valid Sudoku Board", "difficulty": "Medium",
        "pattern": "Hashing", "data_structure": "HashSet",
        "prerequisites": ["HashSet", "2D arrays"], "minutes": 20,
        "outcome": "Encode multiple constraints as composite hash keys.",
        "source": "Classic (LeetCode 36)",
        "description": "Determine whether a partially filled 9×9 Sudoku board is valid: no digit repeats within a row, "
                       "a column, or a 3×3 box. Empty cells are '.'. The board need not be solvable.",
        "io": "Input: board (list[list[str]]). Output: bool.",
        "constraints": "board is 9×9 of '1'-'9' or '.'",
        "hints": ["Which box is cell (r, c) in? (r // 3, c // 3).", "Use one set of seen keys like ('row', r, d)."],
        "function": "is_valid_sudoku",
        "signature": "def is_valid_sudoku(board: list[list[str]]) -> bool:",
        "tests": [
            [[[["5", "3", ".", ".", "7", ".", ".", ".", "."], ["6", ".", ".", "1", "9", "5", ".", ".", "."],
               [".", "9", "8", ".", ".", ".", ".", "6", "."], ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
               ["4", ".", ".", "8", ".", "3", ".", ".", "1"], ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
               [".", "6", ".", ".", ".", ".", "2", "8", "."], [".", ".", ".", "4", "1", "9", ".", ".", "5"],
               [".", ".", ".", ".", "8", ".", ".", "7", "9"]]], True],
            [[[["8", "3", ".", ".", "7", ".", ".", ".", "."], ["6", ".", ".", "1", "9", "5", ".", ".", "."],
               [".", "9", "8", ".", ".", ".", ".", "6", "."], ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
               ["4", ".", ".", "8", ".", "3", ".", ".", "1"], ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
               [".", "6", ".", ".", ".", ".", "2", "8", "."], [".", ".", ".", "4", "1", "9", ".", ".", "5"],
               [".", ".", ".", ".", "8", ".", ".", "7", "9"]]], False],
        ],
        "approaches": [
            {"name": "One pass with composite keys", "idea": "Add (row, d), (col, d), (box, d) to a seen set.",
             "time": "O(81) = O(1)", "space": "O(1)",
             "code": """def is_valid_sudoku(board):
    seen = set()
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d == '.':
                continue
            keys = (('r', r, d), ('c', c, d), ('b', r // 3, c // 3, d))
            if any(k in seen for k in keys):
                return False
            seen.update(keys)
    return True"""},
        ],
        "key_insight": "Composite tuples let one set enforce several uniqueness constraints.",
        "edge_cases": ["Duplicate only within a box"],
    },
    {
        "id": "HSH-007", "title": "First Unique Character", "difficulty": "Easy",
        "pattern": "Frequency Counting", "data_structure": "HashMap",
        "prerequisites": ["HashMap"], "minutes": 10,
        "outcome": "Two-pass pattern: count first, then query in original order.",
        "source": "Classic (LeetCode 387)",
        "description": "Return the index of the first character in `s` that appears exactly once, or -1 if none.",
        "io": "Input: s (str). Output: int.",
        "constraints": "1 <= len(s) <= 10^5; lowercase letters",
        "hints": ["Count everything first; then scan s in order and return the first count of 1."],
        "function": "first_uniq_char",
        "signature": "def first_uniq_char(s: str) -> int:",
        "tests": [[["leetcode"], 0], [["loveleetcode"], 2], [["aabb"], -1], [["swiss"], 1]],
        "approaches": [
            {"name": "Nested check", "idea": "For each char, count it with s.count.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Counter, then scan", "idea": "Two passes.", "time": "O(n)", "space": "O(1) (26 letters)",
             "code": """from collections import Counter

def first_uniq_char(s):
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1"""},
        ],
        "key_insight": "Global information (counts) first, ordered decision second.",
        "edge_cases": ["No unique character"],
    },
    {
        "id": "HSH-008", "title": "Ransom Note", "difficulty": "Easy",
        "pattern": "Frequency Counting", "data_structure": "HashMap",
        "prerequisites": ["HashMap"], "minutes": 10,
        "outcome": "Check multiset containment with counters.",
        "source": "Classic (LeetCode 383)",
        "description": "Return True if `ransom_note` can be built using letters from `magazine`, each magazine letter "
                       "used at most once.",
        "io": "Input: ransom_note, magazine (str). Output: bool.",
        "constraints": "1 <= lengths <= 10^5",
        "hints": ["Every letter's need must be <= its supply."],
        "function": "can_construct",
        "signature": "def can_construct(ransom_note: str, magazine: str) -> bool:",
        "tests": [[["a", "b"], False], [["aa", "ab"], False], [["aa", "aab"], True]],
        "approaches": [
            {"name": "Counter subtraction", "idea": "Counter(note) - Counter(mag) is empty iff constructible.", "time": "O(n + m)", "space": "O(1)",
             "code": """from collections import Counter

def can_construct(ransom_note, magazine):
    return not (Counter(ransom_note) - Counter(magazine))"""},
        ],
        "key_insight": "Counter subtraction drops non-positive counts — a neat containment test.",
        "edge_cases": ["Note longer than magazine"],
    },
    {
        "id": "HSH-009", "title": "Word Pattern Match", "difficulty": "Easy",
        "pattern": "Hashing", "data_structure": "HashMap",
        "prerequisites": ["STR-012"], "minutes": 15,
        "outcome": "Apply bijection checking to tokens instead of characters.",
        "source": "Classic (LeetCode 290)",
        "description": "Given a `pattern` like 'abba' and a space-separated string `s`, return True if there is a "
                       "one-to-one mapping between pattern letters and words of `s`.",
        "io": "Input: pattern, s (str). Output: bool.",
        "constraints": "1 <= len(pattern) <= 300; 1 <= len(s) <= 3000",
        "hints": ["Lengths must match first.", "Same two-map idea as isomorphic strings."],
        "function": "word_pattern",
        "signature": "def word_pattern(pattern: str, s: str) -> bool:",
        "tests": [[["abba", "dog cat cat dog"], True], [["abba", "dog cat cat fish"], False], [["aaaa", "dog cat cat dog"], False], [["aaa", "aa aa aa aa"], False]],
        "approaches": [
            {"name": "Two maps", "idea": "Letter→word and word→letter must agree.", "time": "O(n)", "space": "O(n)",
             "code": """def word_pattern(pattern, s):
    words = s.split()
    if len(words) != len(pattern):
        return False
    return len(set(pattern)) == len(set(words)) == len(set(zip(pattern, words)))"""},
        ],
        "key_insight": "A bijection exists iff #distinct letters = #distinct words = #distinct pairs.",
        "edge_cases": ["Length mismatch"],
    },
    {
        "id": "HSH-010", "title": "Longest Balanced Binary Subarray", "difficulty": "Medium",
        "pattern": "Prefix Sum", "also": ["Hashing"], "data_structure": "HashMap",
        "prerequisites": ["ARR-005"], "minutes": 25,
        "outcome": "Transform the input (0 → -1) so a balance condition becomes 'prefix sum seen before'.",
        "source": "Classic (LeetCode 525 - Contiguous Array)",
        "description": "Given a binary array `nums`, return the maximum length of a contiguous subarray with an equal "
                       "number of 0s and 1s.",
        "io": "Input: nums (list[int] of 0/1). Output: int.",
        "constraints": "1 <= len(nums) <= 10^5",
        "hints": ["Treat 0 as -1. 'Equal count' becomes 'sum is 0'.",
                  "A zero-sum subarray (i, j] means prefix[i] == prefix[j]. Store the FIRST index of each prefix."],
        "function": "find_max_length",
        "signature": "def find_max_length(nums: list[int]) -> int:",
        "tests": [[[[0, 1]], 2], [[[0, 1, 0]], 2], [[[0, 0, 1, 0, 0, 0, 1, 1]], 6], [[[1, 1, 1]], 0]],
        "approaches": [
            {"name": "All subarrays", "idea": "Count zeros/ones for each start.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Prefix balance + first-index map", "idea": "Longest span between equal prefix balances.", "time": "O(n)", "space": "O(n)",
             "code": """def find_max_length(nums):
    first = {0: -1}
    bal = best = 0
    for i, x in enumerate(nums):
        bal += 1 if x == 1 else -1
        if bal in first:
            best = max(best, i - first[bal])
        else:
            first[bal] = i
    return best"""},
        ],
        "comparison": "For *counting* subarrays store how many times a prefix occurred; for *longest* store the first "
                      "index it occurred. Same skeleton, different stored value.",
        "key_insight": "Re-encode the data so the condition becomes a prefix-sum equality.",
        "edge_cases": ["No balanced subarray", "Whole array balanced"],
    },
    {
        "id": "HSH-011", "title": "Subarray Sums Divisible by K", "difficulty": "Medium",
        "pattern": "Prefix Sum", "also": ["Hashing"], "data_structure": "HashMap",
        "prerequisites": ["ARR-005"], "minutes": 25,
        "outcome": "Use prefix sums modulo k: equal remainders mean a divisible difference.",
        "source": "Classic (LeetCode 974)",
        "description": "Return the number of non-empty contiguous subarrays of `nums` whose sum is divisible by `k`.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= len(nums) <= 3·10^4; 2 <= k <= 10^4; negatives allowed",
        "hints": ["(prefix[j] - prefix[i]) % k == 0  ⟺  prefix[j] % k == prefix[i] % k.",
                  "Python's % is always non-negative for positive k, which handles negatives for you."],
        "function": "subarrays_div_by_k",
        "signature": "def subarrays_div_by_k(nums: list[int], k: int) -> int:",
        "tests": [[[[4, 5, 0, -2, -3, 1], 5], 7], [[[5], 9], 0], [[[-1, 2, 9], 2], 2]],
        "approaches": [
            {"name": "Remainder counts", "idea": "Count pairs of equal prefix remainders.", "time": "O(n)", "space": "O(k)",
             "code": """def subarrays_div_by_k(nums, k):
    counts = {0: 1}
    prefix = total = 0
    for x in nums:
        prefix = (prefix + x) % k
        total += counts.get(prefix, 0)
        counts[prefix] = counts.get(prefix, 0) + 1
    return total"""},
        ],
        "key_insight": "Divisibility of a difference = equality of remainders.",
        "edge_cases": ["Negative numbers (language-specific modulo)"],
    },
    {
        "id": "HSH-012", "title": "Intersection of Two Arrays With Counts", "difficulty": "Easy",
        "pattern": "Frequency Counting", "data_structure": "HashMap",
        "prerequisites": ["HashMap"], "minutes": 10,
        "outcome": "Use Counter intersection (&) and understand min-of-counts semantics.",
        "source": "Classic (LeetCode 350 - Intersection of Two Arrays II)",
        "description": "Return the intersection of `nums1` and `nums2`, where each element appears as many times as it "
                       "appears in BOTH arrays. Order does not matter.",
        "io": "Input: nums1, nums2 (list[int]). Output: list[int] (any order).",
        "constraints": "1 <= lengths <= 1000",
        "hints": ["Count one array, then walk the other decrementing counts."],
        "function": "intersect", "compare": "unordered",
        "signature": "def intersect(nums1: list[int], nums2: list[int]) -> list[int]:",
        "tests": [[[[1, 2, 2, 1], [2, 2]], [2, 2]], [[[4, 9, 5], [9, 4, 9, 8, 4]], [4, 9]], [[[1], [2]], []]],
        "approaches": [
            {"name": "Sort + two pointers", "idea": "Advance the smaller value.", "time": "O(n log n + m log m)", "space": "O(1)*"},
            {"name": "Counter intersection", "idea": "Counter & Counter keeps min counts.", "time": "O(n + m)", "space": "O(min(n, m))",
             "code": """from collections import Counter

def intersect(nums1, nums2):
    return list((Counter(nums1) & Counter(nums2)).elements())"""},
        ],
        "comparison": "If arrays are already sorted, two pointers uses O(1) space. Otherwise counting is linear.",
        "key_insight": "Multiset intersection = min of counts.",
        "edge_cases": ["No common elements"],
    },
    {
        "id": "HSH-013", "title": "Four Lists Zero Sum Count", "difficulty": "Medium",
        "pattern": "Hashing", "data_structure": "HashMap",
        "prerequisites": ["HSH-001"], "minutes": 20,
        "outcome": "Meet in the middle: split an O(n⁴) search into two O(n²) halves joined by a hash map.",
        "source": "Classic (LeetCode 454 - 4Sum II)",
        "description": "Given four equal-length lists a, b, c, d, count tuples (i, j, k, l) with "
                       "a[i] + b[j] + c[k] + d[l] == 0.",
        "io": "Input: a, b, c, d (list[int]). Output: int.",
        "constraints": "1 <= n <= 200",
        "hints": ["Count all sums a[i]+b[j] in a dictionary.", "For each c[k]+d[l], add counts of its negation."],
        "function": "four_sum_count",
        "signature": "def four_sum_count(a: list[int], b: list[int], c: list[int], d: list[int]) -> int:",
        "tests": [[[[1, 2], [-2, -1], [-1, 2], [0, 2]], 2], [[[0], [0], [0], [0]], 1]],
        "approaches": [
            {"name": "Four loops", "idea": "Try every tuple.", "time": "O(n⁴)", "space": "O(1)"},
            {"name": "Meet in the middle", "idea": "Hash all pair sums of a,b; look up negated sums of c,d.", "time": "O(n²)", "space": "O(n²)",
             "code": """from collections import Counter

def four_sum_count(a, b, c, d):
    ab = Counter(x + y for x in a for y in b)
    return sum(ab[-(x + y)] for x in c for y in d)"""},
        ],
        "key_insight": "Split a search in half and join halves with a hash map.",
        "edge_cases": ["All zeros"],
    },
    {
        "id": "HSH-014", "title": "Happy Number", "difficulty": "Easy",
        "pattern": "Hashing", "also": ["Fast & Slow Pointers"], "data_structure": "HashSet",
        "prerequisites": ["HashSet"], "minutes": 15,
        "outcome": "Detect cycles in an implicit sequence with a set (or Floyd's algorithm).",
        "source": "Classic (LeetCode 202)",
        "description": "Repeatedly replace `n` with the sum of the squares of its digits. If this reaches 1, n is "
                       "happy; if it loops forever without reaching 1, it is not. Return whether n is happy.",
        "io": "Input: n (int). Output: bool.",
        "constraints": "1 <= n <= 2^31 - 1",
        "hints": ["The sequence either reaches 1 or enters a cycle.", "Store seen values, or use slow/fast pointers."],
        "function": "is_happy",
        "signature": "def is_happy(n: int) -> bool:",
        "tests": [[[19], True], [[2], False], [[1], True], [[7], True]],
        "approaches": [
            {"name": "Seen set", "idea": "Stop when a value repeats.", "time": "O(log n) per step", "space": "O(cycle length)",
             "code": """def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1"""},
            {"name": "Floyd's cycle detection", "idea": "Slow moves 1 step, fast moves 2.", "time": "O(log n) per step", "space": "O(1)",
             "code": """def is_happy(n):
    def nxt(x):
        return sum(int(d) ** 2 for d in str(x))
    slow, fast = n, nxt(n)
    while fast != 1 and slow != fast:
        slow, fast = nxt(slow), nxt(nxt(fast))
    return fast == 1"""},
        ],
        "comparison": "Any deterministic 'next state' function forms a linked list implicitly, so linked-list cycle "
                      "detection applies.",
        "key_insight": "Implicit sequences are linked lists in disguise.",
        "edge_cases": ["n = 1"],
    },
]
