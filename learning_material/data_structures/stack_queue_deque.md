# Stack, Queue & Deque

> LIFO for nesting and undo, FIFO for order of arrival and BFS, deque for both ends. Plus how to design classes around them.

## 1. What is this approach?
- **Stack** (LIFO): push/pop at the top. Python: `list.append` / `list.pop()`.
- **Queue** (FIFO): enqueue at the back, dequeue at the front. Python: `collections.deque` (`append` / `popleft`).
- **Deque**: O(1) at both ends.

## 2. Why was this approach developed?
Many processes have a natural order: the most recent unmatched item must be handled first (brackets, function
calls, undo) → stack; or items must be processed in arrival order (BFS, scheduling, streams) → queue.

## 3. What type of problems require it?
Valid parentheses, expression evaluation (RPN, calculators), decode nested strings, path simplification,
asteroid collision, min stack, BFS, recent-request counters, circular buffers, queue via two stacks.

## 4. How to identify it from problem statements?
Nested/matching structures, "most recent", "undo/back", "evaluate expression" → stack. "In order of arrival",
"process level by level", "last N seconds" → queue.

## 5. What clues indicate this pattern?
Brackets, `..` in paths, collisions with the previous item, `k[...]` nesting, "design a data structure with O(1)
operations", streams with expiry.

## 6. Brute-force approach
Repeatedly scan and remove matched pairs (O(n²)) or re-scan history for each new item.

## 7. Optimized approach
Keep only the *unresolved* items on the stack. Each new item resolves some from the top, then is pushed itself.
Each item is pushed/popped once → O(n). For design problems, store auxiliary state with each entry (e.g. current
minimum).

## 8. Alternative approaches
Recursion (implicit call stack) for nested structures; counters instead of stacks when only one bracket type
exists.

## 9. Comparison of approaches

| Operation | list | deque | Notes |
|---|---|---|---|
| append / pop at end | O(1) | O(1) | stack |
| pop(0) / popleft | **O(n)** | O(1) | always use deque for queues |
| insert at front | O(n) | O(1) (appendleft) | |
| index in middle | O(1) | O(n) | deque is a linked block list |

## 10. Time complexity
O(1) per push/pop; O(n) total for stack-based scans.

## 11. Space complexity
O(n) in the worst case.

## 12. Python implementation
```python
from collections import deque

def is_valid(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

class MinStack:                     # design: store (value, min_so_far)
    def __init__(self):
        self.s = []
    def push(self, v):
        self.s.append((v, min(v, self.s[-1][1]) if self.s else v))
    def pop(self):
        self.s.pop()
    def top(self):
        return self.s[-1][0]
    def get_min(self):
        return self.s[-1][1]

q = deque([1, 2]); q.append(3); q.popleft()     # FIFO
```

## 13. Detailed dry run
"{[]}": push '{' → push '[' → ']' pops '[' ✓ → '}' pops '{' ✓ → stack empty → True.
"([)]": push '(' → push '[' → ')' pops '[' ✗ → False.

## 14. Edge cases
Empty stack on pop, leftover items at the end, multi-digit numbers in expressions, negative numbers ("-11").

## 15. Common mistakes
- `list.pop(0)` as a queue (O(n)).
- Wrong operand order for '-' and '/' (b is popped first).
- `a // b` instead of `int(a / b)` for truncation toward zero.
- Forgetting to check the stack is non-empty.

## 16. When NOT to use this approach
Random access needed (use arrays), priority order needed (heap), or the order is by value rather than time.

## 17. Interview tips
For design problems state each operation's complexity and the invariant ("each entry stores the min of itself and
everything below"). Mention amortized O(1) for two-stack queues.

## 18. Practice problems
STK-001, STK-002, STK-003, STK-008, STK-009, STK-011, STK-012, QUE-001, QUE-002, QUE-004, QUE-006, QUE-007,
QUE-008, QUE-011.
