# Python for DSA — Reference

> The Python tools you reach for in interviews: syntax, operation costs, when to use each, and the mistakes that cost time.

## Lists
**Syntax**
```python
a = [3, 1, 2]
b = [0] * n                      # 1D, safe
grid = [[0] * m for _ in range(n)]   # 2D — NOT [[0] * m] * n
a.append(4); a.pop(); a.pop(0); a.insert(0, x); a.extend(other)
a[i:j]; a[::-1]; a.index(x); a.count(x); x in a
```
**Complexity**

| Operation | Cost |
|---|---|
| index, assign, append, pop() | O(1) (append amortized) |
| pop(0), insert(0, x), remove(x), x in a | O(n) |
| slice a[i:j] | O(j − i) (copies) |
| sort | O(n log n) |

**Use cases:** arrays, stacks (append/pop), DP tables, adjacency lists.
**Common mistakes**
- `[[0] * m] * n` creates n references to one row — editing one row edits all.
- Using `pop(0)` as a queue → O(n) per pop; use `deque`.
- Slicing inside loops silently adds O(n) per iteration.
- Modifying a list while iterating over it.

## Strings
**Syntax**
```python
s = "hello"
s[i]; s[::-1]; s.lower(); s.isalnum(); s.isdigit(); s.split(); " ".join(words)
s.startswith(p); s.find(t)  # -1 if missing; s.index(t) raises
ord('a'); chr(97); s.count('l'); s.replace(a, b)
```
**Complexity:** indexing O(1), slicing O(k), `in`/`find` O(n·m) worst, concatenation `s + t` O(len(s) + len(t)).
**Use cases:** parsing, palindromes, anagrams (with Counter or `[0] * 26`), building output.
**Common mistakes**
- Strings are **immutable**: `s += c` in a loop is O(n²) in the worst case — collect parts in a list and `"".join`.
- `ord(c) - ord('a')` assumes lowercase letters — check the constraints.
- `s.split(" ")` keeps empty strings for multiple spaces; `s.split()` doesn't.

## Dictionaries
**Syntax**
```python
d = {}
d[k] = v; d.get(k, 0); d.setdefault(k, []).append(x)
for k, v in d.items(): ...
k in d; del d[k]; d.pop(k, None); len(d)
```
**Complexity:** get/set/delete/`in` O(1) average (O(n) worst due to collisions). Iteration O(n). Insertion order is
preserved (3.7+).
**Use cases:** value → index (two sum), frequency counting, memoization, graph adjacency, grouping.
**Common mistakes**
- `d[k]` on a missing key raises `KeyError` — use `get` or `defaultdict`.
- Lists can't be keys (unhashable); use tuples.
- Changing a dict's size while iterating over it raises `RuntimeError`.

## Sets
**Syntax**
```python
s = set(); s.add(x); s.discard(x); s.remove(x)  # remove raises if missing
x in s; a | b; a & b; a - b; a ^ b
seen = {(r, c)}                                   # tuples are hashable
```
**Complexity:** add/remove/`in` O(1) average; union/intersection O(len(a) + len(b)).
**Use cases:** visited sets, duplicate detection, sliding-window membership, longest consecutive sequence.
**Common mistakes**
- `{}` is an empty **dict**, not a set — use `set()`.
- Sets are unordered: don't rely on iteration order.

## Tuples
**Syntax**
```python
t = (1, 2); x, y = t; t = (5,)        # one-element tuple needs a comma
a, b = b, a                             # swap
```
**Complexity:** indexing O(1); immutable and hashable (if elements are).
**Use cases:** dict/set keys (coordinates, states), heap entries `(priority, item)`, returning several values.
**Common mistakes**
- `(5)` is just 5 — write `(5,)`.
- Heap entries `(priority, obj)` fail when priorities tie and objects can't be compared — add a counter:
  `(priority, idx, obj)`.

## Stacks
**Syntax**
```python
stack = []
stack.append(x); top = stack[-1]; stack.pop(); if stack: ...
```
**Complexity:** push/pop/peek O(1).
**Use cases:** matching brackets, undo, DFS, monotonic stacks (next greater element), expression evaluation.
**Common mistakes**
- Peeking `stack[-1]` on an empty stack → `IndexError`; check `if stack` first.
- Storing values when you need indices (for widths/distances, store indices).

## Queues and deque
**Syntax**
```python
from collections import deque
q = deque([start]); q.append(x); q.popleft(); q.appendleft(x); q.pop()
q = deque(maxlen=k)                    # bounded: old items fall off
```
**Complexity:** append/pop at either end O(1); indexing the middle O(n).
**Use cases:** BFS, sliding-window maximum (monotonic deque), recent-history windows.
**Common mistakes**
- Using `list.pop(0)` instead of `deque.popleft()` (O(n) vs O(1)).
- Level-order BFS: capture `len(q)` before looping over a level.
- `queue.Queue` is for threads — slower and unnecessary in algorithms.

## Counter
**Syntax**
```python
from collections import Counter
c = Counter("banana")          # {'a': 3, 'n': 2, 'b': 1}
c['z']                           # 0 — missing keys don't raise
c.most_common(2); c1 == c2; c1 - c2; c.update(other); sum(c.values())
```
**Complexity:** building O(n); `most_common(k)` O(n log k); equality O(distinct keys).
**Use cases:** anagrams, frequency-based questions, top-k frequent, window counts.
**Common mistakes**
- Keys with count 0 remain after `c[x] -= 1`; equality ignores zero counts since 3.10, but `len(c)` doesn't —
  `del c[x]` when it reaches 0 if you track distinct counts.
- `c1 - c2` drops negative counts silently.

## defaultdict
**Syntax**
```python
from collections import defaultdict
graph = defaultdict(list); count = defaultdict(int); groups = defaultdict(set)
graph[u].append(v)
```
**Complexity:** same as dict.
**Use cases:** adjacency lists, grouping (group anagrams), counting.
**Common mistakes**
- Reading `d[k]` **creates** the key — checking `if d[k]` in a loop inflates the dict; use `k in d`.
- Iterating over a defaultdict while reading missing keys changes its size.

## heapq
**Syntax**
```python
import heapq
h = []; heapq.heappush(h, x); smallest = heapq.heappop(h); h[0]   # peek
heapq.heapify(arr)                       # O(n), in place
heapq.heappushpop(h, x); heapq.heapreplace(h, x)
heapq.nlargest(k, arr); heapq.nsmallest(k, arr, key=f)
heapq.heappush(h, -x)                    # max-heap via negation
```
**Complexity:** push/pop O(log n), peek O(1), heapify O(n), nlargest O(n log k).
**Use cases:** top-k, k-way merge, Dijkstra, scheduling, two-heaps median.
**Common mistakes**
- Python only has a **min**-heap — negate for max.
- `h[0]` is the smallest, but `h` is not sorted overall.
- Updating an element's priority in place breaks the heap; push a new entry and skip stale ones (lazy deletion).

## Sorting with key
**Syntax**
```python
arr.sort()                              # in place, returns None
b = sorted(arr, reverse=True)           # new list
pairs.sort(key=lambda p: (p[1], -p[0]))  # by second asc, then first desc
words.sort(key=len)
from functools import cmp_to_key
nums.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else 1))   # custom comparator
```
**Complexity:** O(n log n) (Timsort, stable — equal keys keep their original order).
**Use cases:** intervals, greedy ordering, two pointers on sorted data, grouping.
**Common mistakes**
- `arr = arr.sort()` sets arr to `None`.
- Sorting destroys original indices — sort `(value, index)` pairs if you need them.
- Using `reverse=True` when only one key should be descending — negate that key instead.

## lambda
**Syntax:** `lambda args: expression` — a single-expression anonymous function.
```python
key=lambda x: x[1]
max(points, key=lambda p: p[0] ** 2 + p[1] ** 2)
```
**Use cases:** sort/min/max keys, small callbacks.
**Common mistakes**
- Late binding in loops: `[lambda: i for i in range(3)]` all return 2 — bind with `lambda i=i: i`.
- Long multi-step lambdas hurt readability — use `def`.

## enumerate
**Syntax**
```python
for i, x in enumerate(arr):          # index and value
for i, x in enumerate(arr, start=1):
```
**Use cases:** two sum (store index), anywhere you'd write `range(len(arr))` and then `arr[i]`.
**Common mistakes:** unpacking order is `(index, value)`, not the other way round.

## zip
**Syntax**
```python
for a, b in zip(xs, ys): ...
list(zip(*matrix))                   # transpose (tuples)
dict(zip(keys, values))
for prev, cur in zip(arr, arr[1:]):  # adjacent pairs
```
**Complexity:** O(min length); lazy.
**Common mistakes**
- Stops at the shortest input silently — use `itertools.zip_longest` or `strict=True` (3.10+).
- `zip(*matrix)` yields tuples — wrap with `list(...)` when you need to mutate rows.

## Recursion
**Syntax**
```python
import sys
sys.setrecursionlimit(10 ** 6)       # default is ~1000

from functools import lru_cache, cache
@lru_cache(maxsize=None)
def f(i, j): ...
f.cache_clear()
```
**Complexity:** O(depth) stack space; Python calls are relatively slow.
**Use cases:** trees, backtracking, divide and conquer, top-down DP.
**Common mistakes**
- Missing or wrong base case → infinite recursion / `RecursionError`.
- Deep recursion (10⁵ nodes in a linked or skewed structure) — switch to iteration.
- `lru_cache` arguments must be hashable — pass tuples, not lists.
- Mutable default arguments (`def f(path=[])`) persist between calls.
- Backtracking: append `path[:]` (a copy), not `path`.

## Generators
**Syntax**
```python
def neighbors(r, c):
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C:
            yield nr, nc

total = sum(x * x for x in arr)       # generator expression: no list built
any(x < 0 for x in arr); all(...)
```
**Complexity:** O(1) memory per step; lazy evaluation.
**Use cases:** neighbour enumeration, streaming input, short-circuit checks with `any`/`all`.
**Common mistakes:** a generator can be consumed only **once**; `len()` doesn't work on it.

## Useful built-ins
| Built-in | Notes |
|---|---|
| `min/max(it, key=..., default=...)` | `default` avoids errors on empty input |
| `sum`, `abs`, `divmod(a, b)` | `divmod` returns (quotient, remainder) |
| `float('inf')`, `math.inf` | sentinels for min/max |
| `a // b` | floors toward −∞ (−7 // 2 = −4); use `int(a / b)` to truncate toward 0 |
| `bisect.bisect_left/right(arr, x)` | binary search on sorted lists |
| `itertools.accumulate` | prefix sums |
| `itertools.combinations/permutations/product` | small brute-force enumeration |
| `math.gcd`, `math.comb`, `math.isqrt` | number theory helpers |
| `int.bit_count()` | popcount (3.10+) |
| `reversed`, `range(n - 1, -1, -1)` | reverse iteration |
| `str.join`, `map(int, input().split())` | fast I/O-style parsing |
