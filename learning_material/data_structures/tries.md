# Tries (Prefix Trees)

> A tree of characters where words sharing a prefix share a path — prefix queries become O(length of the prefix).

## 1. What is this approach?
Each trie node maps characters to child nodes and marks whether a word ends there. Inserting or searching a word of
length L walks L edges.

## 2. Why was this approach developed?
A hash set answers "is this exact word present?" but not "which words start with this prefix?" without scanning all
words. A trie stores shared prefixes once and answers prefix questions directly.

## 3. What type of problems require it?
Implement trie, autocomplete/search suggestions, wildcard search, word search II (many words in a grid), replace
words by roots, longest word built from prefixes, stream suffix matching, maximum XOR (binary trie).

## 4. How to identify it from problem statements?
Many words + prefix queries, or many patterns to find in one text/grid simultaneously.

## 5. What clues indicate this pattern?
"prefix", "starts with", "autocomplete", "dictionary of words", "wildcard '.'", "find all words from the list in
the board".

## 6. Brute-force approach
For each query, check every word with `startswith`: O(W · L) per query.

## 7. Optimized approach
Insert all words into a trie once. Each query walks the trie: O(L). For multi-pattern search (word search II),
walk the trie *during* the DFS so dead prefixes are pruned immediately.

## 8. Alternative approaches
Sorting + binary search (prefix matches are contiguous in sorted order), hash set of all prefixes, Aho–Corasick
(advanced multi-pattern matching).

## 9. Comparison of approaches

| Approach | Build | Prefix query | Notes |
|---|---|---|---|
| Scan all words | – | O(W·L) | simple |
| Sorted + bisect | O(W log W) | O(L log W) | static data |
| Set of all prefixes | O(W·L²) | O(L) | memory heavy |
| Trie | O(W·L) | O(L) | dynamic inserts, pruning |

## 10. Time complexity
Insert/search O(L).

## 11. Space complexity
O(total characters) in the worst case (no shared prefixes).

## 12. Python implementation
```python
class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node['$'] = True                      # end-of-word marker

    def _walk(self, s):
        node = self.root
        for ch in s:
            node = node.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and '$' in node

    def starts_with(self, prefix):
        return self._walk(prefix) is not None
```

## 13. Detailed dry run
Insert "app", "apple": root → a → p → p ($) → l → e ($). `search("ap")` reaches node 'p' without '$' → False;
`starts_with("ap")` → True; `search("app")` → True.

## 14. Edge cases
Empty string, word that is a prefix of another, case sensitivity, '$' colliding with real characters (use a
separate class with an `is_end` field if needed).

## 15. Common mistakes
- Forgetting the end marker (prefix "app" found as a word after only inserting "apple").
- Recreating the trie per query.
- Not pruning in word search II (TLE).

## 16. When NOT to use this approach
Only exact lookups (use a set), very few words (simple scans), memory-constrained environments.

## 17. Interview tips
A dict-of-dicts trie in Python is short and clear. Explain that the trie shares prefixes and allows pruning.

## 18. Practice problems
TRI-001 to TRI-010, BIT-010.
