# Hashing & Frequency Counting

> Trade memory for time: store what you've seen in a dict/set so "have I seen X?" and "how many X?" cost O(1).

## 1. What is this approach?
A hash map (dict) maps keys to values; a hash set stores keys. Both offer O(1) average insert and lookup. Frequency
counting uses a map from element → count (`collections.Counter`).

## 2. Why was this approach developed?
Many brute-force solutions have an inner loop that *searches* for something: a complement, a duplicate, a match.
Hashing replaces that O(n) search with an O(1) lookup, turning O(n²) into O(n).

## 3. What type of problems require it?
Duplicates, pairs with a property (Two Sum), anagrams/permutations (frequency signatures), grouping by a
canonical key, counting occurrences, first unique element, and prefix-sum counting.

## 4. How to identify it from problem statements?
Whenever you think "for each element, check whether something related exists", or "how many times does X occur".

## 5. What clues indicate this pattern?
- "duplicate", "unique", "first non-repeating", "seen before"
- "two numbers that sum to", "complement"
- "anagram", "same characters", "group"
- "frequency", "most common", "count"
- Unsorted input where order must be preserved (so sorting is not allowed)

## 6. Brute-force approach
For each element, scan the rest: O(n²). For Two Sum, check every pair.

## 7. Optimized approach
One pass. For each x: **look up** what you need (e.g. `target - x`) in the map, **then insert** x. Inserting after
looking up prevents pairing x with itself.

## 8. Alternative approaches
- Sorting + two pointers: O(n log n), O(1) extra space, loses original indices.
- Counting array of fixed size (26 letters): faster constant, O(1) space.
- Bitmask for small alphabets.

## 9. Comparison of approaches

| Approach | Time | Space | Keeps order/indices |
|---|---|---|---|
| Brute force | O(n²) | O(1) | yes |
| Sort + two pointers | O(n log n) | O(1)–O(n) | no |
| Hash map | O(n) avg | O(n) | yes |
| Count array (small alphabet) | O(n) | O(k) | yes |

## 10. Time complexity
O(n) average; worst case O(n²) with pathological collisions (ignored in interviews, but mention "average").

## 11. Space complexity
O(n) for the map, or O(k) for k distinct keys.

## 12. Python implementation
```python
from collections import Counter, defaultdict

def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:      # look up first
            return [seen[target - x], i]
        seen[x] = i                 # then insert

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups[''.join(sorted(w))].append(w)   # canonical key
    return list(groups.values())

counts = Counter("banana")         # Counter({'a': 3, 'n': 2, 'b': 1})
```

## 13. Detailed dry run
Two Sum, nums = [2, 7, 11, 15], target = 9:

| i | x | need = 9 − x | seen before lookup | action |
|---|---|---|---|---|
| 0 | 2 | 7 | {} | not found, seen = {2: 0} |
| 1 | 7 | 2 | {2: 0} | found → return [0, 1] |

## 14. Edge cases
Duplicate values (`[3, 3]`, target 6), negative numbers, empty input, keys that must be hashable (convert lists to
tuples).

## 15. Common mistakes
- Inserting before looking up (pairs x with itself).
- Using a list as a key (unhashable) — use a tuple or string.
- Using `list` membership (`x in some_list`) — that's O(n).
- Forgetting `Counter` subtraction drops non-positive counts.

## 16. When NOT to use this approach
- Input already sorted and O(1) space required → two pointers.
- You need ordering queries (next larger key, range queries) → sorting, BST, binary search.
- Memory is extremely tight.

## 17. Interview tips
Say "I'll trade O(n) space for O(n) time". Mention average vs worst case. Know `Counter`, `defaultdict`,
`setdefault`, and `dict.get(k, 0)`.

## 18. Practice problems
HSH-001, HSH-002, HSH-003, HSH-004, HSH-005, HSH-006, HSH-007, HSH-008, HSH-009, HSH-012, HSH-013, HSH-014,
STR-001, STR-012, ARR-014.
