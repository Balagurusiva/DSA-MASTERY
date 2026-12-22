"""Sliding window: fixed-size windows, variable windows with a validity condition, 'at most K' counting."""

PROBLEMS = [
    {
        "id": "SLW-001", "title": "Maximum Average Subarray of Size K", "difficulty": "Easy",
        "pattern": "Sliding Window", "data_structure": "Array",
        "prerequisites": ["Arrays"], "minutes": 10,
        "outcome": "Slide a fixed window by adding the entering element and removing the leaving one.",
        "source": "Classic (LeetCode 643)",
        "description": "Find the contiguous subarray of length exactly `k` with the maximum average and return that average.",
        "io": "Input: nums (list[int]), k (int). Output: float.",
        "constraints": "1 <= k <= n <= 10^5",
        "hints": ["Recomputing each window's sum is O(k). Update it in O(1): + entering, - leaving."],
        "function": "find_max_average", "compare": "float",
        "signature": "def find_max_average(nums: list[int], k: int) -> float:",
        "tests": [[[[1, 12, -5, -6, 50, 3], 4], 12.75], [[[5], 1], 5.0], [[[2, 1, 5, 1, 3, 2], 3], 3.0]],
        "approaches": [
            {"name": "Recompute every window", "idea": "sum(nums[i:i+k]) for each i.", "time": "O(n·k)", "space": "O(1)"},
            {"name": "Fixed sliding window", "idea": "Maintain the window sum incrementally.", "time": "O(n)", "space": "O(1)",
             "code": """def find_max_average(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best / k"""},
        ],
        "comparison": "Adjacent windows share k-1 elements; recomputation wastes that overlap.",
        "key_insight": "Fixed window: one element enters, one leaves, O(1) update.",
        "edge_cases": ["k == n", "Negative numbers"],
    },
    {
        "id": "SLW-002", "title": "Longest Substring Without Repeating Characters", "difficulty": "Medium",
        "pattern": "Sliding Window", "data_structure": "HashMap",
        "prerequisites": ["HashSet"], "minutes": 20,
        "outcome": "Grow the right edge, shrink the left edge until the window is valid again.",
        "source": "Classic (LeetCode 3)",
        "description": "Return the length of the longest substring of `s` with all distinct characters.",
        "io": "Input: s (str). Output: int.",
        "constraints": "0 <= len(s) <= 5·10^4",
        "hints": [
            "If s[l..r] has a duplicate, so does every longer window containing it — so move l forward.",
            "Store the last index of each character to jump l directly past the duplicate.",
        ],
        "function": "length_of_longest_substring",
        "signature": "def length_of_longest_substring(s: str) -> int:",
        "tests": [[["abcabcbb"], 3], [["bbbbb"], 1], [["pwwkew"], 3], [[""], 0], [["abba"], 2]],
        "approaches": [
            {"name": "Check all substrings", "idea": "O(n²) substrings with a set.", "time": "O(n²)", "space": "O(k)"},
            {"name": "Window with a set", "idea": "Remove from the left until the duplicate leaves.", "time": "O(n)", "space": "O(k)",
             "code": """def length_of_longest_substring(s):
    window = set()
    l = best = 0
    for r, ch in enumerate(s):
        while ch in window:
            window.remove(s[l])
            l += 1
        window.add(ch)
        best = max(best, r - l + 1)
    return best"""},
            {"name": "Window with last-seen index", "idea": "Jump l to last[ch] + 1 (never backwards).", "time": "O(n)", "space": "O(k)",
             "code": """def length_of_longest_substring(s):
    last = {}
    l = best = 0
    for r, ch in enumerate(s):
        if ch in last and last[ch] >= l:
            l = last[ch] + 1
        last[ch] = r
        best = max(best, r - l + 1)
    return best"""},
        ],
        "comparison": "Both windows are O(n) because each index enters and leaves at most once. The index map avoids "
                      "the inner while loop. Note the `last[ch] >= l` guard — 'abba' fails without it.",
        "key_insight": "Validity is monotonic: if a window is invalid, every superset is too → two-pointer window.",
        "edge_cases": ["Empty string", "All same", "'abba' (stale index)"],
    },
    {
        "id": "SLW-003", "title": "Minimum Size Subarray Sum", "difficulty": "Medium",
        "pattern": "Sliding Window", "also": ["Binary Search", "Prefix Sum"], "data_structure": "Array",
        "prerequisites": ["SLW-001"], "minutes": 20,
        "outcome": "Shrink-while-valid windows to find the minimum length.",
        "source": "Classic (LeetCode 209)",
        "description": "Given positive integers `nums` and a positive `target`, return the minimal length of a "
                       "contiguous subarray with sum >= target, or 0 if none exists.",
        "io": "Input: target (int), nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^5; nums[i] >= 1",
        "hints": ["All numbers are positive: growing a window increases the sum, shrinking decreases it.",
                  "Expand r; while the sum is >= target, record length and shrink l."],
        "function": "min_subarray_len",
        "signature": "def min_subarray_len(target: int, nums: list[int]) -> int:",
        "tests": [[[7, [2, 3, 1, 2, 4, 3]], 2], [[4, [1, 4, 4]], 1], [[11, [1, 1, 1, 1, 1, 1, 1, 1]], 0], [[15, [1, 2, 3, 4, 5]], 5]],
        "approaches": [
            {"name": "All subarrays", "idea": "Every start, extend until sum >= target.", "time": "O(n²)", "space": "O(1)"},
            {"name": "Prefix sums + binary search", "idea": "For each start, binary search the first end reaching target.", "time": "O(n log n)", "space": "O(n)"},
            {"name": "Variable sliding window", "idea": "Shrink while valid.", "time": "O(n)", "space": "O(1)",
             "code": """def min_subarray_len(target, nums):
    l = total = 0
    best = float('inf')
    for r, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, r - l + 1)
            total -= nums[l]
            l += 1
    return 0 if best == float('inf') else best"""},
        ],
        "comparison": "The window relies on positivity (monotonic sums). With negatives you'd need prefix sums + a "
                      "monotonic deque (see QUE-005).",
        "key_insight": "Minimum window: shrink while the condition holds. Maximum window: shrink while it fails.",
        "edge_cases": ["No valid subarray", "Single element already >= target"],
    },
    {
        "id": "SLW-004", "title": "Longest Repeating Character Replacement", "difficulty": "Medium",
        "pattern": "Sliding Window", "data_structure": "HashMap",
        "prerequisites": ["SLW-002"], "minutes": 25,
        "outcome": "Express window validity as a formula: length - max_freq <= k.",
        "source": "Classic (LeetCode 424)",
        "description": "You may replace at most `k` characters of uppercase string `s`. Return the length of the "
                       "longest substring that can be made of one repeated letter.",
        "io": "Input: s (str), k (int). Output: int.",
        "constraints": "1 <= len(s) <= 10^5; 0 <= k <= len(s)",
        "hints": ["In a window, the cheapest plan keeps the most frequent letter and replaces the rest.",
                  "Window is valid iff (window length - max frequency) <= k."],
        "function": "character_replacement",
        "signature": "def character_replacement(s: str, k: int) -> int:",
        "tests": [[["ABAB", 2], 4], [["AABABBA", 1], 4], [["AAAA", 0], 4], [["ABCDE", 1], 2]],
        "approaches": [
            {"name": "Sliding window + counts", "idea": "Shrink when replacements needed exceed k.", "time": "O(26·n) or O(n)", "space": "O(26)",
             "code": """from collections import defaultdict

def character_replacement(s, k):
    counts = defaultdict(int)
    l = best = max_freq = 0
    for r, ch in enumerate(s):
        counts[ch] += 1
        max_freq = max(max_freq, counts[ch])
        while (r - l + 1) - max_freq > k:
            counts[s[l]] -= 1
            l += 1
        best = max(best, r - l + 1)
    return best"""},
        ],
        "comparison": "max_freq is never decreased when shrinking. That is safe: the answer only improves when a "
                      "window with a *larger* max_freq appears, so a stale max_freq can't produce a wrong larger answer.",
        "key_insight": "Translate 'can be made valid with k operations' into a counting formula.",
        "edge_cases": ["k = 0", "k >= len(s)"],
    },
    {
        "id": "SLW-005", "title": "Permutation in String", "difficulty": "Medium",
        "pattern": "Sliding Window", "also": ["Frequency Counting"], "data_structure": "HashMap",
        "prerequisites": ["STR-001", "SLW-001"], "minutes": 20,
        "outcome": "Fixed window + frequency signature comparison.",
        "source": "Classic (LeetCode 567)",
        "description": "Return True if some permutation of `s1` appears as a contiguous substring of `s2`.",
        "io": "Input: s1, s2 (str). Output: bool.",
        "constraints": "1 <= len(s1), len(s2) <= 10^4; lowercase letters",
        "hints": ["A permutation of s1 = a window of length len(s1) with the same counts.",
                  "Slide a fixed window and update counts in O(1)."],
        "function": "check_inclusion",
        "signature": "def check_inclusion(s1: str, s2: str) -> bool:",
        "tests": [[["ab", "eidbaooo"], True], [["ab", "eidboaoo"], False], [["adc", "dcda"], True], [["abc", "ab"], False]],
        "approaches": [
            {"name": "Generate permutations", "idea": "n! permutations — hopeless.", "time": "O(n!·m)", "space": "O(n!)"},
            {"name": "Fixed window of counts", "idea": "Compare 26-count arrays as the window slides.", "time": "O(26·m)", "space": "O(26)",
             "code": """def check_inclusion(s1, s2):
    n = len(s1)
    if n > len(s2):
        return False
    need = [0] * 26
    have = [0] * 26
    for ch in s1:
        need[ord(ch) - 97] += 1
    for i, ch in enumerate(s2):
        have[ord(ch) - 97] += 1
        if i >= n:
            have[ord(s2[i - n]) - 97] -= 1
        if have == need:
            return True
    return False"""},
        ],
        "key_insight": "'Permutation/anagram of a pattern' inside text → fixed window + counts.",
        "edge_cases": ["s1 longer than s2"],
    },
    {
        "id": "SLW-006", "title": "Find All Anagram Start Indices", "difficulty": "Medium",
        "pattern": "Sliding Window", "also": ["Frequency Counting"], "data_structure": "HashMap",
        "prerequisites": ["SLW-005"], "minutes": 20,
        "outcome": "Track a 'matches' counter to compare windows in O(1).",
        "source": "Classic (LeetCode 438)",
        "description": "Return all start indices in `s` where a substring is an anagram of `p`.",
        "io": "Input: s, p (str). Output: list[int] in increasing order.",
        "constraints": "1 <= len(s), len(p) <= 3·10^4",
        "hints": ["Same as Permutation in String, but collect every matching start."],
        "function": "find_anagrams",
        "signature": "def find_anagrams(s: str, p: str) -> list[int]:",
        "tests": [[["cbaebabacd", "abc"], [0, 6]], [["abab", "ab"], [0, 1, 2]], [["a", "ab"], []]],
        "approaches": [
            {"name": "Fixed window with Counter", "idea": "Add entering, remove leaving, compare.", "time": "O(26·n)", "space": "O(26)",
             "code": """from collections import Counter

def find_anagrams(s, p):
    k = len(p)
    need = Counter(p)
    window = Counter()
    out = []
    for i, ch in enumerate(s):
        window[ch] += 1
        if i >= k:
            left = s[i - k]
            window[left] -= 1
            if window[left] == 0:
                del window[left]
        if window == need:
            out.append(i - k + 1)
    return out"""},
        ],
        "key_insight": "Delete zero-count keys so Counter equality works.",
        "edge_cases": ["p longer than s", "Overlapping matches"],
    },
    {
        "id": "SLW-007", "title": "Minimum Window Substring", "difficulty": "Hard",
        "pattern": "Sliding Window", "data_structure": "HashMap",
        "prerequisites": ["SLW-003", "SLW-006"], "minutes": 40,
        "outcome": "Combine a need-map, a 'formed' counter and shrink-while-valid for the minimum window.",
        "source": "Classic (LeetCode 76)",
        "description": "Return the shortest substring of `s` that contains every character of `t` (including "
                       "duplicates). Return '' if none exists. The answer is unique.",
        "io": "Input: s, t (str). Output: str.",
        "constraints": "1 <= len(s), len(t) <= 10^5",
        "hints": [
            "Expand r until the window covers t. Then shrink l as long as it still covers t.",
            "Track `missing` = number of characters of t still needed, so the coverage check is O(1).",
        ],
        "function": "min_window",
        "signature": "def min_window(s: str, t: str) -> str:",
        "tests": [[["ADOBECODEBANC", "ABC"], "BANC"], [["a", "a"], "a"], [["a", "aa"], ""], [["aa", "aa"], "aa"]],
        "approaches": [
            {"name": "All substrings", "idea": "Check coverage of each.", "time": "O(n²·k)", "space": "O(k)"},
            {"name": "Variable window + missing counter", "idea": "Expand to cover, shrink to minimise.", "time": "O(n + m)", "space": "O(k)",
             "code": """from collections import Counter

def min_window(s, t):
    need = Counter(t)
    missing = len(t)
    l = 0
    best = (float('inf'), 0, 0)
    for r, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if r - l + 1 < best[0]:
                best = (r - l + 1, l, r + 1)
            need[s[l]] += 1
            if need[s[l]] > 0:
                missing += 1
            l += 1
    return "" if best[0] == float('inf') else s[best[1]:best[2]]"""},
        ],
        "comparison": "need[ch] going negative means 'surplus' — those characters can be dropped from the left "
                      "without breaking coverage. Every index enters and leaves once: O(n).",
        "key_insight": "Keep a single integer summarising validity so checks are O(1).",
        "edge_cases": ["t longer than s", "Duplicate characters in t"],
    },
    {
        "id": "SLW-008", "title": "Max Consecutive Ones With K Flips", "difficulty": "Medium",
        "pattern": "Sliding Window", "data_structure": "Array",
        "prerequisites": ["SLW-004"], "minutes": 15,
        "outcome": "Reframe 'flip at most k' as 'window contains at most k zeros'.",
        "source": "Classic (LeetCode 1004)",
        "description": "Given a binary array and `k`, return the maximum number of consecutive 1s if you may flip at "
                       "most k zeros.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["Longest window with at most k zeros."],
        "function": "longest_ones",
        "signature": "def longest_ones(nums: list[int], k: int) -> int:",
        "tests": [[[[1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2], 6], [[[0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3], 10], [[[0, 0], 0], 0]],
        "approaches": [
            {"name": "Window with zero count", "idea": "Shrink while zeros > k.", "time": "O(n)", "space": "O(1)",
             "code": """def longest_ones(nums, k):
    l = zeros = best = 0
    for r, x in enumerate(nums):
        zeros += x == 0
        while zeros > k:
            zeros -= nums[l] == 0
            l += 1
        best = max(best, r - l + 1)
    return best"""},
        ],
        "key_insight": "Rephrase operations as a constraint on window contents.",
        "edge_cases": ["k = 0", "All zeros"],
    },
    {
        "id": "SLW-009", "title": "Maximum Points From Card Ends", "difficulty": "Medium",
        "pattern": "Sliding Window", "data_structure": "Array",
        "prerequisites": ["SLW-001"], "minutes": 20,
        "outcome": "Use the complement: taking k from the ends = leaving a middle window of n-k.",
        "source": "Classic (LeetCode 1423)",
        "description": "Cards are in a row with points `card_points`. In each of `k` steps take one card from the "
                       "left or right end. Return the maximum total points.",
        "io": "Input: card_points (list[int]), k (int). Output: int.",
        "constraints": "1 <= k <= n <= 10^5",
        "hints": ["The cards you DON'T take form a contiguous window of size n - k.",
                  "Maximise taken = total - minimise the remaining window."],
        "function": "max_score",
        "signature": "def max_score(card_points: list[int], k: int) -> int:",
        "tests": [[[[1, 2, 3, 4, 5, 6, 1], 3], 12], [[[2, 2, 2], 2], 4], [[[9, 7, 7, 9, 7, 7, 9], 7], 55], [[[1, 1000, 1], 1], 1]],
        "approaches": [
            {"name": "Recursion on choices", "idea": "Left or right each step.", "time": "O(2^k)", "space": "O(k)"},
            {"name": "Complement window", "idea": "Minimum-sum window of size n-k.", "time": "O(n)", "space": "O(1)",
             "code": """def max_score(card_points, k):
    n = len(card_points)
    size = n - k
    total = sum(card_points)
    if size == 0:
        return total
    window = sum(card_points[:size])
    lowest = window
    for i in range(size, n):
        window += card_points[i] - card_points[i - size]
        lowest = min(lowest, window)
    return total - lowest"""},
        ],
        "key_insight": "When choices come from both ends, look at the contiguous part you leave behind.",
        "edge_cases": ["k == n"],
    },
    {
        "id": "SLW-010", "title": "Longest Subarray With At Most K Distinct Values", "difficulty": "Medium",
        "pattern": "Sliding Window", "data_structure": "HashMap",
        "prerequisites": ["SLW-002"], "minutes": 20,
        "outcome": "Maintain a count map and shrink when the number of distinct keys exceeds k.",
        "source": "Classic (LeetCode 340 / 904 - Fruit Into Baskets is k = 2)",
        "description": "Return the length of the longest contiguous subarray of `nums` containing at most `k` distinct values.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= n <= 10^5; 0 <= k <= n",
        "hints": ["len(counts) is the number of distinct values in the window — delete keys that reach 0."],
        "function": "longest_k_distinct",
        "signature": "def longest_k_distinct(nums: list[int], k: int) -> int:",
        "tests": [[[[1, 2, 1, 2, 3], 2], 4], [[[1, 2, 1], 2], 3], [[[0, 1, 2, 2], 2], 3], [[[1, 2, 3, 2, 2], 2], 4], [[[1, 2], 0], 0]],
        "approaches": [
            {"name": "Window + count map", "idea": "Shrink while distinct > k.", "time": "O(n)", "space": "O(k)",
             "code": """from collections import defaultdict

def longest_k_distinct(nums, k):
    counts = defaultdict(int)
    l = best = 0
    for r, x in enumerate(nums):
        counts[x] += 1
        while len(counts) > k:
            counts[nums[l]] -= 1
            if counts[nums[l]] == 0:
                del counts[nums[l]]
            l += 1
        best = max(best, r - l + 1)
    return best"""},
        ],
        "key_insight": "'At most k distinct' is monotonic → classic variable window.",
        "edge_cases": ["k = 0", "k >= distinct values"],
    },
    {
        "id": "SLW-011", "title": "Subarrays With Exactly K Distinct", "difficulty": "Hard",
        "pattern": "Sliding Window", "data_structure": "HashMap",
        "prerequisites": ["SLW-010"], "minutes": 35,
        "outcome": "Count 'exactly K' as atMost(K) - atMost(K-1).",
        "source": "Classic (LeetCode 992)",
        "description": "Return the number of contiguous subarrays of `nums` with exactly `k` distinct values.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= n <= 2·10^4; 1 <= k <= n",
        "hints": ["'Exactly k' is not monotonic, but 'at most k' is.",
                  "For each r, the window [l, r] with at most k distinct contributes r - l + 1 subarrays."],
        "function": "subarrays_with_k_distinct",
        "signature": "def subarrays_with_k_distinct(nums: list[int], k: int) -> int:",
        "tests": [[[[1, 2, 1, 2, 3], 2], 7], [[[1, 2, 1, 3, 4], 3], 3], [[[1, 1, 1], 1], 6]],
        "approaches": [
            {"name": "Enumerate subarrays", "idea": "Track distinct count for each start.", "time": "O(n²)", "space": "O(n)"},
            {"name": "atMost(k) - atMost(k-1)", "idea": "Two monotonic counts subtract to 'exactly'.", "time": "O(n)", "space": "O(k)",
             "code": """from collections import defaultdict

def subarrays_with_k_distinct(nums, k):
    def at_most(k):
        counts = defaultdict(int)
        l = total = 0
        for r, x in enumerate(nums):
            counts[x] += 1
            while len(counts) > k:
                counts[nums[l]] -= 1
                if counts[nums[l]] == 0:
                    del counts[nums[l]]
                l += 1
            total += r - l + 1
        return total
    return at_most(k) - at_most(k - 1)"""},
        ],
        "comparison": "A window can't directly count 'exactly k' because shrinking might be required or not. Two "
                      "'at most' windows are each monotonic, and their difference is exact.",
        "key_insight": "exactly(k) = atMost(k) - atMost(k-1).",
        "edge_cases": ["k = 1 with all equal values"],
    },
    {
        "id": "SLW-012", "title": "Count Nice Subarrays", "difficulty": "Medium",
        "pattern": "Sliding Window", "also": ["Prefix Sum"], "data_structure": "Array",
        "prerequisites": ["SLW-011"], "minutes": 25,
        "outcome": "Transfer the atMost trick (or prefix counts) to a new condition.",
        "source": "Classic (LeetCode 1248)",
        "description": "A subarray is 'nice' if it contains exactly `k` odd numbers. Return the number of nice subarrays.",
        "io": "Input: nums (list[int]), k (int). Output: int.",
        "constraints": "1 <= n <= 5·10^4; 1 <= k <= n",
        "hints": ["Map each number to 1 if odd else 0 — now it's 'subarrays with sum exactly k'."],
        "function": "number_of_subarrays",
        "signature": "def number_of_subarrays(nums: list[int], k: int) -> int:",
        "tests": [[[[1, 1, 2, 1, 1], 3], 2], [[[2, 4, 6], 1], 0], [[[2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2], 16]],
        "approaches": [
            {"name": "Prefix count of odds", "idea": "Count earlier prefixes with odd-count = current - k.", "time": "O(n)", "space": "O(n)",
             "code": """from collections import defaultdict

def number_of_subarrays(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    odds = total = 0
    for x in nums:
        odds += x % 2
        total += seen[odds - k]
        seen[odds] += 1
    return total"""},
        ],
        "key_insight": "Transform elements so the problem becomes one you already know.",
        "edge_cases": ["No odd numbers"],
    },
]
