# Input Constraints Analysis

> The constraints section secretly tells you the intended complexity — and therefore the family of solutions.

## Why constraints matter

Problem setters choose limits so that the intended solution passes and naive solutions fail. If n ≤ 10⁵, an O(n²)
solution (10¹⁰ operations) will time out, so the intended solution is O(n log n) or better. Reading constraints
FIRST narrows your search before you think about algorithms.

## The table to memorize (Python ≈ 10⁷ ops/sec)

| Constraint | Max complexity | What it suggests |
|---|---|---|
| n ≤ 10 | O(n!·n) | Permutations, backtracking |
| n ≤ 20 | O(2ⁿ·n) | Subsets, bitmasks |
| n ≤ 40 | O(2^(n/2)) | Meet in the middle |
| n ≤ 200–500 | O(n³) | Interval DP, Floyd–Warshall |
| n ≤ 2,000–5,000 | O(n²) | 2D DP, pairs, LCS/edit distance |
| n ≤ 10⁵–2·10⁵ | O(n log n) | Sort, heap, binary search, segment tree |
| n ≤ 10⁶–10⁷ | O(n) | Linear scan, two pointers, prefix sums, hashing |
| value ≤ 10⁹–10¹⁸ | O(log V) | Binary search on value, math, fast power |

## Other things to read in the constraints

| Constraint detail | Implication |
|---|---|
| "values can be negative" | Sliding window on sums breaks → prefix sums + hash map, Kadane |
| "all values positive" | Window sums are monotonic → sliding window works |
| "array is sorted" | Two pointers / binary search |
| "values in range [1, n]" | Index as hash (cyclic sort, marking by sign), counting sort |
| "lowercase letters only" | Fixed alphabet of 26 → count arrays, O(26) = O(1) |
| "answer fits in 32-bit" / "return modulo 10⁹+7" | Answers are huge → counting DP |
| "unique solution" | You can return as soon as you find one |
| "k ≤ n" small k | O(n log k) heap, or O(n·k) may be fine |
| grid m, n ≤ 200 | O(m·n) BFS/DFS is fine; O((m·n)²) is not |

## Worked example

> "Given nums (1 ≤ n ≤ 10⁵, −10⁴ ≤ nums[i] ≤ 10⁴), count subarrays with sum k."

- n ≤ 10⁵ → need O(n) or O(n log n). Brute force O(n²) = 10¹⁰ → too slow.
- Negative values → sliding window is invalid.
- Subarray sum → prefix sums. Counting pairs of prefixes → hash map.
- **Answer: prefix sum + hash map, O(n).** You reached the approach purely from constraints + clues.

## Common mistakes

- Ignoring constraints and starting with an approach you like.
- Missing "may contain negatives" and using a sliding window.
- Over-optimizing: if n ≤ 1000, a clean O(n²) solution is correct and expected.

## Interview tips

Interviewers often omit constraints. **Ask**: "How large can n be? Can values be negative? Is the input sorted?"
That question alone signals experience.
