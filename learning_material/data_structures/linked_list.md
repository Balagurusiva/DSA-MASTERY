# Linked Lists

> Nodes connected by pointers: O(1) insert/delete when you hold the node, O(n) access. Master four moves — dummy head, reverse, find middle, merge.

## 1. What is this approach?
A singly linked list is a chain of `ListNode(val, next)`. Doubly linked lists add `prev`. Problems are about
rewiring pointers safely, usually in O(1) extra space.

## 2. Why was this approach developed?
Arrays need O(n) shifts to insert/delete in the middle. Linked lists make that O(1) given the node — the reason LRU
caches and many OS structures use them.

## 3. What type of problems require it?
Reverse (whole or in groups), merge sorted lists, remove nth from end, reorder, palindrome check, add numbers,
detect cycles, sort a list, LRU cache.

## 4. How to identify it from problem statements?
The input is a `ListNode`, or the design needs O(1) reordering/removal of arbitrary elements (LRU).

## 5. What clues indicate this pattern?
"head of a linked list", "in place", "without extra space", "k-th from end", "middle", "cycle", "least recently used".

## 6. Brute-force approach
Copy values into a Python list, manipulate the list, rebuild. O(n) space — often disallowed.

## 7. Optimized approach
The four primitives:
1. **Dummy head** — `dummy = ListNode(0, head)` removes special cases for the first node.
2. **Reverse** — prev/curr/next walk.
3. **Middle** — slow/fast pointers.
4. **Merge** — tail pointer attaching the smaller node.
Harder problems are combinations (reorder = middle + reverse + merge).

## 8. Alternative approaches
Recursion (elegant, O(n) stack); arrays of nodes (O(n) space but simpler indexing).

## 9. Comparison of approaches

| Operation | Array | Linked list |
|---|---|---|
| Access i-th | O(1) | O(n) |
| Insert/delete at known node | O(n) | O(1) |
| Insert at front | O(n) | O(1) |
| Memory locality | excellent | poor |

## 10. Time complexity
O(n) traversals; O(1) per pointer operation.

## 11. Space complexity
O(1) for iterative pointer manipulation; O(n) for recursion.

## 12. Python implementation
```python
def reverse(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next   # save next, rewire, advance
    return prev

def merge(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next
```

## 13. Detailed dry run
Reverse 1 → 2 → 3:

| step | prev | head | list state |
|---|---|---|---|
| start | None | 1 | 1→2→3 |
| 1 | 1 | 2 | 1→None, 2→3 |
| 2 | 2 | 3 | 2→1→None |
| 3 | 3 | None | 3→2→1→None |

## 14. Edge cases
Empty list, single node, two nodes, removing the head, odd vs even length, cycles.

## 15. Common mistakes
- Losing the rest of the list (overwrite `next` before saving it).
- Python multiple assignment order bugs — evaluate right side first, assign left to right: be careful when the same
  attribute appears twice.
- Forgetting to cut the list when splitting (`slow.next = None`).
- Returning `head` instead of `dummy.next`.

## 16. When NOT to use this approach
Random access, binary search, cache-friendly iteration — arrays win.

## 17. Interview tips
Draw boxes and arrows before coding. Use a dummy node whenever the head might change. State O(1) space.

## 18. Practice problems
LNK-001, LNK-002, LNK-005, LNK-006, LNK-007, LNK-010, LNK-011, LNK-012, LNK-013, LNK-014.
