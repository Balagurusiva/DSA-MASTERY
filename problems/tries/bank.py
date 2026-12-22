"""Tries: prefix trees for word storage, prefix queries, wildcard search and grid word search."""

PROBLEMS = [
    {
        "id": "TRI-001", "title": "Implement a Trie", "difficulty": "Medium",
        "pattern": "Trie", "also": ["Design"], "data_structure": "Trie",
        "prerequisites": ["HashMap", "Trees"], "minutes": 20, "kind": "design",
        "outcome": "Build the trie node (children dict + end flag) and its three core operations.",
        "source": "Classic (LeetCode 208)",
        "description": "Implement Trie with insert(word), search(word) -> bool (exact word) and starts_with(prefix) -> bool.",
        "io": "Class Trie with insert, search, starts_with.",
        "constraints": "1 <= len(word) <= 2000; up to 3·10^4 calls",
        "hints": ["Each node: dict of children + is_end flag.", "search and starts_with share the same walk; only the final check differs."],
        "function": "Trie",
        "signature": "class Trie:\n    def __init__(self):\n    def insert(self, word: str) -> None:\n    def search(self, word: str) -> bool:\n    def starts_with(self, prefix: str) -> bool:",
        "tests": [[["Trie", "insert", "search", "search", "starts_with", "insert", "search"],
                   [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]], [None, None, True, False, True, None, True]]],
        "approaches": [
            {"name": "Dict-of-children trie", "idea": "Walk character by character.", "time": "O(L) per operation", "space": "O(total characters)",
             "code": """class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node['$'] = True

    def _walk(self, s):
        node = self.root
        for ch in s:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and '$' in node

    def starts_with(self, prefix):
        return self._walk(prefix) is not None"""},
        ],
        "comparison": "A hash set answers exact lookups in O(L) too, but prefix queries would need scanning every "
                      "word. The trie shares prefixes so prefix queries are O(L).",
        "key_insight": "Shared prefixes → shared paths.",
        "edge_cases": ["Word that is a prefix of another", "Search before insert"],
    },
    {
        "id": "TRI-002", "title": "Word Dictionary With Wildcards", "difficulty": "Medium",
        "pattern": "Trie", "also": ["Design", "Backtracking"], "data_structure": "Trie",
        "prerequisites": ["TRI-001"], "minutes": 25, "kind": "design",
        "outcome": "Branch DFS through all children when a wildcard appears.",
        "source": "Classic (LeetCode 211)",
        "description": "Design WordDictionary with add_word(word) and search(word) where '.' matches any single letter.",
        "io": "Class WordDictionary with add_word and search -> bool.",
        "constraints": "1 <= len(word) <= 25; at most 2 dots per search",
        "hints": ["On '.', try every child recursively."],
        "function": "WordDictionary",
        "signature": "class WordDictionary:\n    def __init__(self):\n    def add_word(self, word: str) -> None:\n    def search(self, word: str) -> bool:",
        "tests": [[["WordDictionary", "add_word", "add_word", "add_word", "search", "search", "search", "search"],
                   [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]], [None, None, None, None, False, True, True, True]]],
        "approaches": [
            {"name": "Trie + DFS on wildcards", "idea": "Recursive matching.", "time": "O(L) without dots, O(26^d · L) with d dots", "space": "O(total chars)",
             "code": """class WordDictionary:
    def __init__(self):
        self.root = {}

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node['$'] = True

    def search(self, word):
        def dfs(node, i):
            if i == len(word):
                return '$' in node
            ch = word[i]
            if ch == '.':
                return any(dfs(child, i + 1) for key, child in node.items() if key != '$')
            return ch in node and dfs(node[ch], i + 1)
        return dfs(self.root, 0)"""},
        ],
        "key_insight": "Wildcards turn a single path into a bounded DFS.",
        "edge_cases": ["All dots", "Word shorter than stored words"],
    },
    {
        "id": "TRI-003", "title": "Word Search II", "difficulty": "Hard",
        "pattern": "Trie", "also": ["Backtracking"], "data_structure": "Trie",
        "prerequisites": ["TRI-001", "BKT-011"], "minutes": 45,
        "outcome": "Search all words at once by walking the trie during grid DFS, pruning dead prefixes.",
        "source": "Classic (LeetCode 212)",
        "description": "Return all words from `words` that can be formed on `board` via adjacent cells (each cell used "
                       "once per word). Any order.",
        "io": "Input: board (list[list[str]]), words (list[str]). Output: list[str].",
        "constraints": "1 <= m, n <= 12; 1 <= len(words) <= 3·10^4",
        "hints": ["Running Word Search once per word is too slow.",
                  "Insert all words into a trie; DFS from each cell following trie edges only."],
        "function": "find_words", "compare": "unordered",
        "signature": "def find_words(board: list[list[str]], words: list[str]) -> list[str]:",
        "tests": [[[[["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]], ["oath", "pea", "eat", "rain"]], ["eat", "oath"]],
                  [[[["a", "b"], ["c", "d"]], ["abcb"]], []]],
        "approaches": [
            {"name": "Word Search per word", "idea": "Repeat BKT-011 for each word.", "time": "O(W · m·n · 3^L)", "space": "O(L)"},
            {"name": "Trie-guided DFS", "idea": "One DFS per cell explores all words simultaneously.", "time": "O(m·n·3^L)", "space": "O(total chars)",
             "code": """def find_words(board, words):
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node['$'] = w
    m, n = len(board), len(board[0])
    found = []

    def dfs(r, c, parent):
        ch = board[r][c]
        node = parent[ch]
        if '$' in node:
            found.append(node.pop('$'))      # avoid duplicates
        board[r][c] = '#'
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] in node:
                dfs(nr, nc, node)
        board[r][c] = ch
        if not node:
            parent.pop(ch)                    # prune finished branches

    for r in range(m):
        for c in range(n):
            if board[r][c] in root:
                dfs(r, c, root)
    return found"""},
        ],
        "comparison": "The trie lets one DFS check all words sharing a prefix; pruning empty branches keeps later "
                      "searches fast.",
        "key_insight": "Many patterns in one text/grid → put the patterns in a trie.",
        "edge_cases": ["Duplicate finds", "Words sharing prefixes"],
    },
    {
        "id": "TRI-004", "title": "Replace Words With Roots", "difficulty": "Medium",
        "pattern": "Trie", "data_structure": "Trie",
        "prerequisites": ["TRI-001"], "minutes": 20,
        "outcome": "Find the shortest stored prefix of a word.",
        "source": "Classic (LeetCode 648)",
        "description": "Replace every word in `sentence` with the shortest root from `dictionary` that is its prefix (if any).",
        "io": "Input: dictionary (list[str]), sentence (str). Output: str.",
        "constraints": "1 <= len(dictionary) <= 1000; 1 <= len(sentence) <= 10^6",
        "hints": ["Walk the trie along the word; stop at the first end-of-word marker."],
        "function": "replace_words",
        "signature": "def replace_words(dictionary: list[str], sentence: str) -> str:",
        "tests": [[[["cat", "bat", "rat"], "the cattle was rattled by the battery"], "the cat was rat by the bat"],
                  [[["a", "b", "c"], "aadsfasf absbs bbab cadsfafs"], "a a b c"]],
        "approaches": [
            {"name": "Check all roots per word", "idea": "startswith for every root.", "time": "O(W · R · L)", "space": "O(1)"},
            {"name": "Trie shortest prefix", "idea": "Stop at the first end marker.", "time": "O(total chars)", "space": "O(dictionary chars)",
             "code": """def replace_words(dictionary, sentence):
    root = {}
    for w in dictionary:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node['$'] = True

    def shortest(word):
        node = root
        for i, ch in enumerate(word):
            if ch not in node:
                return word
            node = node[ch]
            if '$' in node:
                return word[:i + 1]
        return word

    return ' '.join(shortest(w) for w in sentence.split())"""},
        ],
        "key_insight": "Trie walks find all stored prefixes of a word in one pass.",
        "edge_cases": ["No root matches", "Root equals the word"],
    },
    {
        "id": "TRI-005", "title": "Search Suggestions System", "difficulty": "Medium",
        "pattern": "Trie", "also": ["Binary Search", "Sorting"], "data_structure": "Trie",
        "prerequisites": ["TRI-001"], "minutes": 25,
        "outcome": "Compare a trie with sorting + binary search for prefix autocomplete.",
        "source": "Classic (LeetCode 1268)",
        "description": "After typing each character of `search_word`, return up to 3 lexicographically smallest products "
                       "that start with the typed prefix.",
        "io": "Input: products (list[str]), search_word (str). Output: list[list[str]].",
        "constraints": "1 <= len(products) <= 1000",
        "hints": ["Sort products; for each prefix binary search the first candidate and take up to 3 that match."],
        "function": "suggested_products",
        "signature": "def suggested_products(products: list[str], search_word: str) -> list[list[str]]:",
        "tests": [[[["mobile", "mouse", "moneypot", "monitor", "mousepad"], "mouse"],
                   [["mobile", "moneypot", "monitor"], ["mobile", "moneypot", "monitor"], ["mouse", "mousepad"], ["mouse", "mousepad"], ["mouse", "mousepad"]]],
                  [[["havana"], "tatiana"], [[], [], [], [], [], [], []]]],
        "approaches": [
            {"name": "Sort + binary search", "idea": "Matches of a prefix are contiguous in sorted order.", "time": "O(n log n + L log n)", "space": "O(1)",
             "code": """from bisect import bisect_left

def suggested_products(products, search_word):
    products.sort()
    out, prefix = [], ''
    for ch in search_word:
        prefix += ch
        i = bisect_left(products, prefix)
        out.append([p for p in products[i:i + 3] if p.startswith(prefix)])
    return out"""},
            {"name": "Trie with top-3 lists", "idea": "Store the 3 smallest words at each node.", "time": "O(total chars)", "space": "O(total chars)"},
        ],
        "comparison": "Sorting + binary search is simpler and great for static data; the trie wins with frequent inserts.",
        "key_insight": "In sorted order, all strings with a prefix form one contiguous block.",
        "edge_cases": ["No matches for a prefix"],
    },
    {
        "id": "TRI-006", "title": "Longest Word Built One Letter at a Time", "difficulty": "Medium",
        "pattern": "Trie", "also": ["Hashing", "Sorting"], "data_structure": "Trie",
        "prerequisites": ["TRI-001"], "minutes": 20,
        "outcome": "Use a set or trie to verify every prefix exists.",
        "source": "Classic (LeetCode 720)",
        "description": "Return the longest word in `words` that can be built one character at a time by other words in "
                       "`words` (every prefix must be present). Ties → lexicographically smallest. '' if none.",
        "io": "Input: words (list[str]). Output: str.",
        "constraints": "1 <= len(words) <= 1000",
        "hints": ["Sort words; a word is buildable if word[:-1] is buildable."],
        "function": "longest_word",
        "signature": "def longest_word(words: list[str]) -> str:",
        "tests": [[[["w", "wo", "wor", "worl", "world"]], "world"], [[["a", "banana", "app", "appl", "ap", "apply", "apple"]], "apple"], [[["b"]], "b"]],
        "approaches": [
            {"name": "Sort + buildable set", "idea": "Shorter words processed first.", "time": "O(n log n · L)", "space": "O(n·L)",
             "code": """def longest_word(words):
    buildable = {''}
    best = ''
    for w in sorted(words):
        if w[:-1] in buildable:
            buildable.add(w)
            if len(w) > len(best):
                best = w
    return best"""},
        ],
        "key_insight": "Sorted order guarantees prefixes are processed before extensions.",
        "edge_cases": ["Ties broken lexicographically (sorted order + strict >)"],
    },
    {
        "id": "TRI-007", "title": "Map Sum Pairs", "difficulty": "Medium",
        "pattern": "Trie", "also": ["Design"], "data_structure": "Trie",
        "prerequisites": ["TRI-001"], "minutes": 20, "kind": "design",
        "outcome": "Store aggregate values on trie nodes and update with deltas.",
        "source": "Classic (LeetCode 677)",
        "description": "Design MapSum: insert(key, val) sets key's value (overwriting); sum(prefix) returns the total of "
                       "values of keys starting with prefix.",
        "io": "Class MapSum with insert(key, val) and sum(prefix) -> int.",
        "constraints": "up to 50 calls",
        "hints": ["Each node stores the sum of values below it. On overwrite, add the delta (new - old)."],
        "function": "MapSum",
        "signature": "class MapSum:\n    def __init__(self):\n    def insert(self, key: str, val: int) -> None:\n    def sum(self, prefix: str) -> int:",
        "tests": [[["MapSum", "insert", "sum", "insert", "sum", "insert", "sum"], [[], ["apple", 3], ["ap"], ["app", 2], ["ap"], ["apple", 1], ["ap"]], [None, None, 3, None, 5, None, 3]]],
        "approaches": [
            {"name": "Trie with prefix sums", "idea": "Delta updates along the path.", "time": "O(L)", "space": "O(total chars)",
             "code": """class MapSum:
    def __init__(self):
        self.root = {'#': 0}
        self.values = {}

    def insert(self, key, val):
        delta = val - self.values.get(key, 0)
        self.values[key] = val
        node = self.root
        node['#'] += delta
        for ch in key:
            node = node.setdefault(ch, {'#': 0})
            node['#'] += delta

    def sum(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node:
                return 0
            node = node[ch]
        return node['#']"""},
        ],
        "key_insight": "Augment tree nodes with aggregates; update with deltas.",
        "edge_cases": ["Overwriting an existing key"],
    },
    {
        "id": "TRI-008", "title": "Concatenated Words", "difficulty": "Hard",
        "pattern": "Trie", "also": ["1D DP", "Hashing"], "data_structure": "Trie",
        "prerequisites": ["DPR-007"], "minutes": 40,
        "outcome": "Combine word-break DP with a dictionary of shorter words.",
        "source": "Classic (LeetCode 472)",
        "description": "Return all words in `words` that are formed by concatenating at least two shorter words from the list. Any order.",
        "io": "Input: words (list[str], distinct). Output: list[str].",
        "constraints": "1 <= len(words) <= 10^4",
        "hints": ["Process words by length; check each with word-break against previously seen words."],
        "function": "find_all_concatenated_words", "compare": "unordered",
        "signature": "def find_all_concatenated_words(words: list[str]) -> list[str]:",
        "tests": [[[["cat", "cats", "catsdogcats", "dog", "dogcatsdog", "hippopotamuses", "rat", "ratcatdogcat"]], ["catsdogcats", "dogcatsdog", "ratcatdogcat"]],
                  [[["cat", "dog", "catdog"]], ["catdog"]]],
        "approaches": [
            {"name": "Sort by length + word break", "idea": "dp[i]: prefix of length i splits into known words.", "time": "O(n · L²)", "space": "O(n·L)",
             "code": """def find_all_concatenated_words(words):
    known, out = set(), []
    for w in sorted(words, key=len):
        if not w:
            continue
        dp = [True] + [False] * len(w)
        for i in range(1, len(w) + 1):
            for j in range(i):
                if dp[j] and w[j:i] in known:
                    dp[i] = True
                    break
        if dp[-1]:
            out.append(w)
        known.add(w)
    return out"""},
        ],
        "comparison": "Only shorter words can be parts, so processing by length makes 'at least two parts' automatic.",
        "key_insight": "Order of processing can enforce problem constraints for free.",
        "edge_cases": ["Empty string in input"],
    },
    {
        "id": "TRI-009", "title": "Stream Suffix Matcher", "difficulty": "Hard",
        "pattern": "Trie", "also": ["Design"], "data_structure": "Trie",
        "prerequisites": ["TRI-001"], "minutes": 40, "kind": "design",
        "outcome": "Store reversed words to match suffixes of a growing stream.",
        "source": "Classic (LeetCode 1032 - Stream of Characters)",
        "description": "Design StreamChecker(words): query(letter) appends a letter to the stream and returns True if "
                       "some suffix of the stream is a word in `words`.",
        "io": "Class StreamChecker with query(letter) -> bool.",
        "constraints": "1 <= len(words) <= 2000; up to 4·10^4 queries",
        "hints": ["Reverse every word into a trie. On each query walk the trie from the newest letter backwards."],
        "function": "StreamChecker",
        "signature": "class StreamChecker:\n    def __init__(self, words: list[str]):\n    def query(self, letter: str) -> bool:",
        "tests": [[["StreamChecker", "query", "query", "query", "query", "query", "query", "query", "query", "query", "query", "query", "query"],
                   [[["cd", "f", "kl"]], ["a"], ["b"], ["c"], ["d"], ["e"], ["f"], ["g"], ["h"], ["i"], ["j"], ["k"], ["l"]],
                   [None, False, False, False, True, False, True, False, False, False, False, False, True]]],
        "approaches": [
            {"name": "Reversed-word trie", "idea": "Walk backwards over the recent stream.", "time": "O(max word length) per query", "space": "O(total chars)",
             "code": """class StreamChecker:
    def __init__(self, words):
        self.root = {}
        self.max_len = max(len(w) for w in words)
        for w in words:
            node = self.root
            for ch in reversed(w):
                node = node.setdefault(ch, {})
            node['$'] = True
        self.stream = []

    def query(self, letter):
        self.stream.append(letter)
        node = self.root
        for ch in reversed(self.stream[-self.max_len:]):
            if ch not in node:
                return False
            node = node[ch]
            if '$' in node:
                return True
        return False"""},
        ],
        "key_insight": "Suffix matching = prefix matching on reversed strings.",
        "edge_cases": ["Overlapping words"],
    },
    {
        "id": "TRI-010", "title": "Magic Dictionary (One Edit)", "difficulty": "Medium",
        "pattern": "Trie", "also": ["Hashing", "Design"], "data_structure": "Trie",
        "prerequisites": ["TRI-002"], "minutes": 25, "kind": "design",
        "outcome": "Use wildcard pattern keys in a hash map to match words differing by exactly one letter.",
        "source": "Classic (LeetCode 676)",
        "description": "Design MagicDictionary: build_dict(words) stores distinct words; search(word) returns True if "
                       "changing EXACTLY one character of word gives a stored word.",
        "io": "Class MagicDictionary with build_dict and search -> bool.",
        "constraints": "1 <= len(words) <= 100",
        "hints": ["Key each word by patterns like 'h*llo' -> count/which words.",
                  "A match must come from a different original word (or a pattern shared by 2+ words)."],
        "function": "MagicDictionary",
        "signature": "class MagicDictionary:\n    def __init__(self):\n    def build_dict(self, dictionary: list[str]) -> None:\n    def search(self, search_word: str) -> bool:",
        "tests": [[["MagicDictionary", "build_dict", "search", "search", "search", "search"],
                   [[], [["hello", "leetcode"]], ["hello"], ["hhllo"], ["hell"], ["leetcoded"]], [None, None, False, True, False, False]]],
        "approaches": [
            {"name": "Wildcard pattern map", "idea": "pattern -> set of words producing it.", "time": "O(L²) per word", "space": "O(total · L)",
             "code": """from collections import defaultdict

class MagicDictionary:
    def __init__(self):
        self.patterns = defaultdict(set)

    def build_dict(self, dictionary):
        for w in dictionary:
            for i in range(len(w)):
                self.patterns[w[:i] + '*' + w[i + 1:]].add(w)

    def search(self, search_word):
        for i in range(len(search_word)):
            words = self.patterns.get(search_word[:i] + '*' + search_word[i + 1:], set())
            if words - {search_word}:
                return True
        return False"""},
            {"name": "Trie DFS with one allowed mismatch", "idea": "Branch once on a different letter.", "time": "O(26 · L)", "space": "O(total chars)"},
        ],
        "key_insight": "Precompute all 'one-hole' patterns so fuzzy matching becomes exact lookup.",
        "edge_cases": ["Searching a stored word itself"],
    },
]
