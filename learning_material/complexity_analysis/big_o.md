# Time & Space Complexity (Big O, Ω, Θ)

> How to measure algorithms by how their cost GROWS with input size — and how to compute it quickly.

## What is complexity analysis?

Complexity describes how running time (or memory) grows as the input size n grows. We ignore constants and
lower-order terms because, for large n, growth rate dominates: an O(n) algorithm with a big constant eventually
beats any O(n²) algorithm.

## The three notations

| Notation | Meaning | Analogy | Example |
|---|---|---|---|
| **O(f(n))** — Big O | Upper bound: grows **no faster** than f(n) | "at most" | Linear search is O(n) |
| **Ω(f(n))** — Big Omega | Lower bound: grows **at least** as fast as f(n) | "at least" | Any comparison sort is Ω(n log n) |
| **Θ(f(n))** — Big Theta | Tight bound: both O and Ω | "exactly, up to constants" | Merge sort is Θ(n log n) |

Interviews say "Big O" but usually mean the tight worst-case bound. Be precise when it matters: quicksort is
O(n²) worst case but Θ(n log n) on average.

**Best / average / worst case** are about *which input* you consider; O/Ω/Θ are about *bounding a function*.
Don't confuse them: "best case of linear search is O(1)" is a valid statement.

## Common growth rates (fastest to slowest)

| Complexity | Name | n = 10⁶ operations ≈ | Typical source |
|---|---|---|---|
| O(1) | constant | 1 | hash lookup, arithmetic |
| O(log n) | logarithmic | 20 | binary search, heap push |
| O(n) | linear | 10⁶ | single scan |
| O(n log n) | linearithmic | 2·10⁷ | sorting, n heap operations |
| O(n²) | quadratic | 10¹² ❌ | nested loops over pairs |
| O(2ⁿ) | exponential | ∞ ❌ | all subsets |
| O(n!) | factorial | ∞ ❌ | all permutations |

Rule of thumb: Python does roughly **10⁷ simple operations per second**.

## How to compute time complexity

1. **Sequential blocks add**: O(n) + O(n log n) = O(n log n) (keep the dominant term).
2. **Nested loops multiply**: a loop of n containing a loop of m is O(n·m).
3. **Halving loops are logarithmic**: `while n > 0: n //= 2` → O(log n).
4. **Watch hidden costs in Python**:
   - `x in list` is O(n); `x in set` is O(1) average.
   - `list.pop(0)` and `list.insert(0, x)` are O(n); use `collections.deque`.
   - Slicing `a[i:j]` copies → O(j − i).
   - String `+=` in a loop can be O(n²); build a list and `''.join` it.
   - `sorted()` is O(n log n).
5. **Amortized analysis** for loops whose inner work is bounded in total (each element pushed/popped once).
6. **Recursion**: count calls × work per call, or solve the recurrence (see *Recursion Complexity*).

## How to compute space complexity

Count **extra** memory as a function of n: new arrays, hash maps, the recursion stack (depth × frame size), and
queues. Usually the output itself is not counted — say so explicitly in an interview.

| Code | Extra space |
|---|---|
| a few variables | O(1) |
| `seen = set(nums)` | O(n) |
| recursion of depth n | O(n) — even without explicit data structures! |
| 2D DP table m × n | O(m·n) |

## Worked examples

```python
for i in range(n):            # n
    for j in range(i, n):     # n - i  → total n(n+1)/2 = O(n²)
        ...

i = 1
while i < n:                  # i doubles: 1, 2, 4, ... → O(log n)
    i *= 2

for x in nums:                # n
    if x in seen_list:        # O(n) each!  → O(n²) total. Use a set → O(n).
        ...
```

## Common mistakes

- Forgetting the recursion stack in space complexity.
- Calling `.index()`, `.count()`, `in` on lists inside loops (hidden O(n)).
- Claiming "O(1) space" while slicing or building new strings.
- Writing O(n + m) as O(n) when m is an independent input size.
- Saying hash maps are "always O(1)" — they're O(1) **average**; worst case O(n).

## Interview tips

- State time AND space, and say average vs worst when they differ.
- Name variables in the complexity: "O(n·k) where k is the word length".
- If asked to optimize, first say which term dominates and why.
