# Amortized Analysis

> Why some algorithms with "nested loops" are still O(n): average cost per operation over a whole sequence.

## What it is

Amortized analysis bounds the **total** cost of a sequence of operations, then divides by the number of
operations. An individual operation may be expensive, but expensive operations are rare enough that the average is
small. It is a *guarantee*, not a probability — unlike average-case analysis.

## Classic example 1 — dynamic arrays (Python list append)

A list has capacity c. When full, it allocates ~2c and copies everything (O(n)). But copies happen at sizes
1, 2, 4, 8, ..., n → total copying ≤ 2n. So n appends cost O(n) total → **O(1) amortized per append**.

## Classic example 2 — every element enters and leaves once

```python
for r in range(n):                 # outer loop: n
    while window_invalid():        # looks nested...
        l += 1                     # ...but l only ever increases, at most n times TOTAL
```

The inner loop runs at most n times **across the entire algorithm**, so the whole thing is O(n). The same argument
proves O(n) for:

- Sliding window (left pointer only moves forward)
- Monotonic stack (each index pushed once, popped at most once)
- Monotonic deque (same)
- Queue from two stacks (each element moved from inbox to outbox once)
- Longest consecutive sequence (inner while runs only from sequence starts)

## How to apply it: the "potential" question

Ask: **"How many times can this inner operation happen in total, not per iteration?"** If each element can be
processed by the inner loop a constant number of times overall, the total is O(n).

## Example 3 — union-find

With path compression and union by rank, m operations cost O(m·α(n)), where α (inverse Ackermann) ≤ 4 for any
realistic n. Effectively O(1) amortized per operation.

## Common mistakes

- Declaring a sliding window O(n²) because of the nested while loop.
- Declaring something amortized O(1) when the pointer can move *backwards* (then the argument breaks).
- Confusing amortized (worst-case guarantee over a sequence) with average case (depends on random input).

## Interview tip

When you write a nested loop in an O(n) solution, proactively say: *"This looks quadratic, but each index is
pushed and popped at most once, so it's O(n) amortized."* It shows deep understanding.
