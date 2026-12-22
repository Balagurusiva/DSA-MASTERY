"""Strings: counting, two pointers on characters, expansion, parsing."""

PROBLEMS = [
    {
        "id": "STR-001", "title": "Valid Anagram", "difficulty": "Easy",
        "pattern": "Frequency Counting", "data_structure": "HashMap",
        "prerequisites": ["Strings", "HashMap"], "minutes": 10,
        "outcome": "Use character counts as a fingerprint to compare multisets.",
        "source": "Classic (LeetCode 242)",
        "description": "Return True if `t` is an anagram of `s` — the same characters with the same counts, in any order.",
        "io": "Input: s, t (str). Output: bool.",
        "constraints": "1 <= len(s), len(t) <= 5·10^4; lowercase English letters",
        "hints": ["Different lengths can never be anagrams.", "Compare character frequencies."],
        "function": "is_anagram",
        "signature": "def is_anagram(s: str, t: str) -> bool:",
        "tests": [[["anagram", "nagaram"], True], [["rat", "car"], False], [["a", "ab"], False], [["listen", "silent"], True]],
        "approaches": [
            {"name": "Sort both", "idea": "Sorted strings are equal iff anagrams.", "time": "O(n log n)", "space": "O(n)",
             "code": """def is_anagram(s, t):
    return sorted(s) == sorted(t)"""},
            {"name": "Count characters", "idea": "Counter(s) == Counter(t).", "time": "O(n)", "space": "O(k) for alphabet size k",
             "code": """from collections import Counter

def is_anagram(s, t):
    return len(s) == len(t) and Counter(s) == Counter(t)"""},
        ],
        "comparison": "Sorting is a canonical form (simple, O(n log n)). Counting is linear. Both ideas — canonical "
                      "form and frequency signature — reappear in Group Anagrams and sliding-window anagram search.",
        "key_insight": "Anagram = same frequency map.",
        "edge_cases": ["Different lengths", "Unicode (use Counter, not a 26-array)"],
    },
    {
        "id": "STR-002", "title": "Valid Palindrome (Alphanumeric)", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "String",
        "prerequisites": ["Strings"], "minutes": 10,
        "outcome": "Use converging pointers and skip irrelevant characters without building a new string.",
        "source": "Classic (LeetCode 125)",
        "description": "A phrase is a palindrome if, after lower-casing and removing all non-alphanumeric characters, "
                       "it reads the same forward and backward. Return True if `s` is such a palindrome.",
        "io": "Input: s (str). Output: bool.",
        "constraints": "1 <= len(s) <= 2·10^5",
        "hints": ["Move left and right pointers inward, skipping characters where str.isalnum() is False."],
        "function": "is_palindrome",
        "signature": "def is_palindrome(s: str) -> bool:",
        "tests": [[["A man, a plan, a canal: Panama"], True], [["race a car"], False], [[" "], True], [["0P"], False]],
        "approaches": [
            {"name": "Clean + reverse", "idea": "Build the filtered string and compare with its reverse.", "time": "O(n)", "space": "O(n)"},
            {"name": "Two pointers", "idea": "Compare from both ends, skipping non-alphanumerics.", "time": "O(n)", "space": "O(1)",
             "code": """def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True"""},
        ],
        "key_insight": "Symmetry checks → pointers from both ends.",
        "edge_cases": ["Only punctuation", "Digits vs letters ('0P')"],
    },
    {
        "id": "STR-003", "title": "Longest Common Prefix", "difficulty": "Easy",
        "pattern": "Brute Force / Simulation", "data_structure": "String",
        "prerequisites": ["Strings"], "minutes": 10,
        "outcome": "Practise vertical scanning and early termination.",
        "source": "Classic (LeetCode 14)",
        "description": "Return the longest string that is a prefix of every string in `strs`. Return '' if none.",
        "io": "Input: strs (list[str]). Output: str.",
        "constraints": "1 <= len(strs) <= 200; 0 <= len(strs[i]) <= 200",
        "hints": ["Compare column by column: character i of every string.", "Stop at the first mismatch or the shortest string's end."],
        "function": "longest_common_prefix",
        "signature": "def longest_common_prefix(strs: list[str]) -> str:",
        "tests": [[[["flower", "flow", "flight"]], "fl"], [[["dog", "racecar", "car"]], ""], [[["alone"]], "alone"], [[["", "a"]], ""]],
        "approaches": [
            {"name": "Vertical scan", "idea": "Check each column across all strings.", "time": "O(S) total characters", "space": "O(1)",
             "code": """def longest_common_prefix(strs):
    first = strs[0]
    for i, ch in enumerate(first):
        for s in strs[1:]:
            if i >= len(s) or s[i] != ch:
                return first[:i]
    return first"""},
            {"name": "Sort, compare first & last", "idea": "After sorting, the common prefix of all = prefix of the extremes.",
             "time": "O(S log n)", "space": "O(1)"},
        ],
        "key_insight": "The answer can only shrink; stop at the first disagreement.",
        "edge_cases": ["Empty string in list", "Single string"],
    },
    {
        "id": "STR-004", "title": "Reverse Words in a String", "difficulty": "Medium",
        "pattern": "Two Pointers", "data_structure": "String",
        "prerequisites": ["Strings"], "minutes": 15,
        "outcome": "Handle whitespace edge cases and know Python's split() semantics.",
        "source": "Classic (LeetCode 151)",
        "description": "Reverse the order of words in `s`. Words are separated by one or more spaces. The result must "
                       "have single spaces between words and no leading/trailing spaces.",
        "io": "Input: s (str). Output: str.",
        "constraints": "1 <= len(s) <= 10^4; at least one word",
        "hints": ["str.split() with no argument splits on runs of whitespace and drops empty parts."],
        "function": "reverse_words",
        "signature": "def reverse_words(s: str) -> str:",
        "tests": [[["the sky is blue"], "blue is sky the"], [["  hello world  "], "world hello"], [["a good   example"], "example good a"]],
        "approaches": [
            {"name": "Split + reverse", "idea": "Pythonic and O(n).", "time": "O(n)", "space": "O(n)",
             "code": """def reverse_words(s):
    return " ".join(reversed(s.split()))"""},
            {"name": "Manual scan from the end", "idea": "Walk backwards collecting words — what you'd do without split().",
             "time": "O(n)", "space": "O(n)",
             "code": """def reverse_words(s):
    words, i = [], len(s) - 1
    while i >= 0:
        while i >= 0 and s[i] == ' ':
            i -= 1
        if i < 0:
            break
        j = i
        while j >= 0 and s[j] != ' ':
            j -= 1
        words.append(s[j + 1:i + 1])
        i = j
    return " ".join(words)"""},
        ],
        "comparison": "Interviewers may ask you to avoid split(); know the manual scan. Python strings are immutable, "
                      "so 'in place' is not possible without a list.",
        "key_insight": "Know your language's string API and its edge-case behaviour.",
        "edge_cases": ["Leading/trailing spaces", "Multiple spaces between words"],
    },
    {
        "id": "STR-005", "title": "Run-Length Encoding", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "String",
        "prerequisites": ["Strings"], "minutes": 15,
        "outcome": "Group consecutive equal elements with a start/end pointer pair.",
        "source": "Classic (variant of LeetCode 443 - String Compression)",
        "description": "Compress `s` by replacing each run of the same character with the character followed by the "
                       "run length. Runs of length 1 are written as just the character. Example: 'aaabcc' -> 'a3bc2'.",
        "io": "Input: s (str). Output: str.",
        "constraints": "0 <= len(s) <= 10^4",
        "hints": ["For each run, move a second pointer while the character stays the same."],
        "function": "run_length_encode",
        "signature": "def run_length_encode(s: str) -> str:",
        "tests": [[["aaabcc"], "a3bc2"], [["abc"], "abc"], [[""], ""], [["zzzzzzzzzzzz"], "z12"]],
        "approaches": [
            {"name": "Group with two pointers", "idea": "i = run start, j scans to run end.", "time": "O(n)", "space": "O(n)",
             "code": """def run_length_encode(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        run = j - i
        out.append(s[i] + (str(run) if run > 1 else ""))
        i = j
    return "".join(out)"""},
        ],
        "key_insight": "Build output in a list and join once — repeated string += can be O(n²).",
        "edge_cases": ["Empty string", "Run length >= 10 (multi-digit)"],
    },
    {
        "id": "STR-006", "title": "Longest Palindromic Substring", "difficulty": "Medium",
        "pattern": "Two Pointers", "also": ["2D DP"], "data_structure": "String",
        "prerequisites": ["Two Pointers"], "minutes": 25,
        "outcome": "Use expand-around-center and know the DP alternative.",
        "source": "Classic (LeetCode 5)",
        "description": "Return the longest substring of `s` that is a palindrome. If several have the same maximum "
                       "length, return the one that starts first.",
        "io": "Input: s (str). Output: str.",
        "constraints": "1 <= len(s) <= 1000",
        "hints": [
            "Every palindrome mirrors around its center.",
            "There are 2n-1 centers: each character and each gap between characters.",
            "Expand outward from each center while the ends match.",
        ],
        "function": "longest_palindrome",
        "signature": "def longest_palindrome(s: str) -> str:",
        "tests": [[["babad"], "bab"], [["cbbd"], "bb"], [["a"], "a"], [["forgeeksskeegfor"], "geeksskeeg"]],
        "approaches": [
            {"name": "Check all substrings", "idea": "O(n²) substrings × O(n) check.", "time": "O(n³)", "space": "O(1)"},
            {"name": "DP table", "idea": "dp[i][j] = s[i]==s[j] and dp[i+1][j-1].", "time": "O(n²)", "space": "O(n²)"},
            {"name": "Expand around center", "idea": "Grow from 2n-1 centers.", "time": "O(n²)", "space": "O(1)",
             "code": """def longest_palindrome(s):
    best_l, best_r = 0, 0

    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return l + 1, r - 1

    for i in range(len(s)):
        for l, r in (expand(i, i), expand(i, i + 1)):
            if r - l > best_r - best_l:
                best_l, best_r = l, r
    return s[best_l:best_r + 1]"""},
        ],
        "comparison": "DP and expansion are both O(n²) time; expansion needs no table. Manacher's algorithm is O(n) "
                      "but rarely expected. Clue: palindromic *substring* → centers; palindromic *subsequence* → DP.",
        "key_insight": "Enumerate centers, not substrings.",
        "edge_cases": ["Even-length palindromes", "Whole string is a palindrome", "Single character"],
    },
    {
        "id": "STR-007", "title": "Is Subsequence", "difficulty": "Easy",
        "pattern": "Two Pointers", "data_structure": "String",
        "prerequisites": ["Strings"], "minutes": 10,
        "outcome": "Use a pointer per sequence that advance at different rates.",
        "source": "Classic (LeetCode 392)",
        "description": "Return True if `s` is a subsequence of `t` — i.e. `s` can be formed by deleting some "
                       "characters of `t` without reordering the rest.",
        "io": "Input: s, t (str). Output: bool.",
        "constraints": "0 <= len(s) <= 100; 0 <= len(t) <= 10^4",
        "hints": ["Greedily match each character of s with the earliest possible character of t."],
        "function": "is_subsequence",
        "signature": "def is_subsequence(s: str, t: str) -> bool:",
        "tests": [[["abc", "ahbgdc"], True], [["axc", "ahbgdc"], False], [["", "abc"], True], [["b", ""], False]],
        "approaches": [
            {"name": "Two pointers", "idea": "Advance i in s only on a match; always advance j in t.", "time": "O(len t)", "space": "O(1)",
             "code": """def is_subsequence(s, t):
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)"""},
        ],
        "key_insight": "Matching greedily as early as possible never hurts (leaves the most room).",
        "edge_cases": ["Empty s is always a subsequence", "Empty t"],
    },
    {
        "id": "STR-008", "title": "Roman Numeral to Integer", "difficulty": "Easy",
        "pattern": "Brute Force / Simulation", "data_structure": "HashMap",
        "prerequisites": ["HashMap"], "minutes": 15,
        "outcome": "Turn a rule description into a clean single-pass algorithm.",
        "source": "Classic (LeetCode 13)",
        "description": "Convert a valid Roman numeral (I=1, V=5, X=10, L=50, C=100, D=500, M=1000) to an integer. "
                       "A smaller value before a larger one is subtracted (IV = 4, CM = 900).",
        "io": "Input: s (str). Output: int.",
        "constraints": "1 <= len(s) <= 15; value in [1, 3999]",
        "hints": ["If a symbol's value is less than the next symbol's value, subtract it; otherwise add it."],
        "function": "roman_to_int",
        "signature": "def roman_to_int(s: str) -> int:",
        "tests": [[["III"], 3], [["LVIII"], 58], [["MCMXCIV"], 1994], [["IX"], 9]],
        "approaches": [
            {"name": "Look-ahead rule", "idea": "Subtract when the next symbol is larger.", "time": "O(n)", "space": "O(1)",
             "code": """def roman_to_int(s):
    val = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    for i, ch in enumerate(s):
        if i + 1 < len(s) and val[ch] < val[s[i + 1]]:
            total -= val[ch]
        else:
            total += val[ch]
    return total"""},
        ],
        "key_insight": "Find the single rule that covers all special cases instead of listing them.",
        "edge_cases": ["Subtractive pairs at the end", "Repeated symbols"],
    },
    {
        "id": "STR-009", "title": "Parse Integer From String", "difficulty": "Medium",
        "pattern": "Brute Force / Simulation", "data_structure": "String",
        "prerequisites": ["Strings"], "minutes": 20,
        "outcome": "Write careful parsing code: whitespace, sign, digits, overflow clamping.",
        "source": "Classic (LeetCode 8 - String to Integer (atoi))",
        "description": "Convert `s` to a 32-bit signed integer: skip leading spaces, read an optional '+' or '-', then "
                       "read digits until a non-digit. If no digits are read, return 0. Clamp the result to "
                       "[-2^31, 2^31 - 1].",
        "io": "Input: s (str). Output: int.",
        "constraints": "0 <= len(s) <= 200",
        "hints": ["Process in stages with an index.", "Clamp at the end (Python ints don't overflow)."],
        "function": "my_atoi",
        "signature": "def my_atoi(s: str) -> int:",
        "tests": [[["42"], 42], [["   -42"], -42], [["4193 with words"], 4193], [["words 987"], 0],
                  [["-91283472332"], -2147483648], [["+-12"], 0], [[""], 0]],
        "approaches": [
            {"name": "Staged scan", "idea": "Whitespace → sign → digits → clamp.", "time": "O(n)", "space": "O(1)",
             "code": """def my_atoi(s):
    i, n = 0, len(s)
    while i < n and s[i] == ' ':
        i += 1
    sign = 1
    if i < n and s[i] in '+-':
        sign = -1 if s[i] == '-' else 1
        i += 1
    num = 0
    while i < n and s[i].isdigit():
        num = num * 10 + int(s[i])
        i += 1
    num *= sign
    return max(-2**31, min(2**31 - 1, num))"""},
        ],
        "key_insight": "Parsing problems are about enumerating edge cases before coding.",
        "edge_cases": ["Only spaces", "Sign without digits", "Overflow", "Letters before digits"],
    },
    {
        "id": "STR-010", "title": "Find First Occurrence of Substring", "difficulty": "Easy",
        "pattern": "Brute Force / Simulation", "data_structure": "String",
        "prerequisites": ["Strings"], "minutes": 15,
        "outcome": "Implement naive pattern matching and know KMP exists for the worst case.",
        "source": "Classic (LeetCode 28)",
        "description": "Return the index of the first occurrence of `needle` in `haystack`, or -1 if it does not occur. "
                       "Do not use str.find / str.index.",
        "io": "Input: haystack, needle (str). Output: int.",
        "constraints": "1 <= len(haystack), len(needle) <= 10^4",
        "hints": ["Try every start position i where the needle could fit and compare."],
        "function": "str_str",
        "signature": "def str_str(haystack: str, needle: str) -> int:",
        "tests": [[["sadbutsad", "sad"], 0], [["leetcode", "leeto"], -1], [["hello", "ll"], 2], [["a", "a"], 0]],
        "approaches": [
            {"name": "Sliding comparison", "idea": "Compare the needle at each start.", "time": "O(n·m)", "space": "O(1)",
             "code": """def str_str(haystack, needle):
    n, m = len(haystack), len(needle)
    for i in range(n - m + 1):
        if haystack[i:i + m] == needle:
            return i
    return -1"""},
            {"name": "KMP", "idea": "Pre-compute the longest proper prefix-suffix table to never re-scan.", "time": "O(n + m)", "space": "O(m)",
             "code": """def str_str(haystack, needle):
    lps = [0] * len(needle)
    k = 0
    for i in range(1, len(needle)):
        while k and needle[i] != needle[k]:
            k = lps[k - 1]
        if needle[i] == needle[k]:
            k += 1
        lps[i] = k
    k = 0
    for i, ch in enumerate(haystack):
        while k and ch != needle[k]:
            k = lps[k - 1]
        if ch == needle[k]:
            k += 1
        if k == len(needle):
            return i - k + 1
    return -1"""},
        ],
        "comparison": "Naive matching is fine for interview constraints. KMP avoids re-comparing characters by "
                      "reusing the matched prefix — worth understanding, rarely required to code.",
        "key_insight": "When a partial match fails, KMP knows how much of it can still be reused.",
        "edge_cases": ["Needle longer than haystack", "Needle equals haystack"],
    },
    {
        "id": "STR-011", "title": "Count Palindromic Substrings", "difficulty": "Medium",
        "pattern": "Two Pointers", "also": ["2D DP"], "data_structure": "String",
        "prerequisites": ["STR-006"], "minutes": 20,
        "outcome": "Reuse expand-around-center to count rather than find the maximum.",
        "source": "Classic (LeetCode 647)",
        "description": "Return the number of palindromic substrings in `s`. Substrings at different positions count "
                       "separately even if they are equal.",
        "io": "Input: s (str). Output: int.",
        "constraints": "1 <= len(s) <= 1000",
        "hints": ["Every successful expansion step from a center is exactly one palindrome."],
        "function": "count_substrings",
        "signature": "def count_substrings(s: str) -> int:",
        "tests": [[["abc"], 3], [["aaa"], 6], [["abba"], 6]],
        "approaches": [
            {"name": "Expand around center", "idea": "Count expansions from 2n-1 centers.", "time": "O(n²)", "space": "O(1)",
             "code": """def count_substrings(s):
    count = 0
    for center in range(2 * len(s) - 1):
        l = center // 2
        r = l + center % 2
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1
    return count"""},
        ],
        "key_insight": "Same enumeration (centers), different aggregation (count instead of max).",
        "edge_cases": ["All identical characters"],
    },
    {
        "id": "STR-012", "title": "Isomorphic Strings", "difficulty": "Easy",
        "pattern": "Hashing", "data_structure": "HashMap",
        "prerequisites": ["HashMap"], "minutes": 15,
        "outcome": "Enforce a one-to-one mapping using two dictionaries.",
        "source": "Classic (LeetCode 205)",
        "description": "Two strings are isomorphic if the characters of `s` can be consistently replaced to get `t`, "
                       "with no two characters mapping to the same character. Return True if they are isomorphic.",
        "io": "Input: s, t (str) of equal length. Output: bool.",
        "constraints": "1 <= len(s) == len(t) <= 5·10^4",
        "hints": ["One map is not enough: 'ab' -> 'aa' passes s→t but breaks uniqueness.", "Keep s→t and t→s maps."],
        "function": "is_isomorphic",
        "signature": "def is_isomorphic(s: str, t: str) -> bool:",
        "tests": [[["egg", "add"], True], [["foo", "bar"], False], [["paper", "title"], True], [["badc", "baba"], False]],
        "approaches": [
            {"name": "Two maps", "idea": "Check both directions of the mapping.", "time": "O(n)", "space": "O(k)",
             "code": """def is_isomorphic(s, t):
    st, ts = {}, {}
    for a, b in zip(s, t):
        if st.setdefault(a, b) != b or ts.setdefault(b, a) != a:
            return False
    return True"""},
        ],
        "key_insight": "Bijection = consistent in both directions.",
        "edge_cases": ["Two characters mapping to the same character"],
    },
]
