# Trees & Binary Search Trees

> Hierarchical data solved with recursion: return subtree information upward (post-order) or pass path information downward (pre-order); BFS for levels.

## 1. What is this approach?
A binary tree node has `val`, `left`, `right`. Traversals: **pre-order** (node, left, right), **in-order** (left,
node, right — sorted for BSTs), **post-order** (left, right, node), **level-order** (BFS). A **BST** keeps
left < node < right for every subtree.

## 2. Why was this approach developed?
Trees model hierarchies and enable O(log n) search when balanced. Recursive traversal handles any tree shape with
a few lines of code.

## 3. What type of problems require it?
Depth/height/diameter/balance, path sums, LCA, validation of BSTs, k-th smallest, level-order views, construction
from traversals, maximum path sum, serialisation.

## 4. How to identify it from problem statements?
The input is a `TreeNode` root, or the data has parent/child relationships.

## 5. What clues indicate this pattern?
"root", "subtree", "depth", "level", "ancestor", "path from root to leaf", "BST", "sorted order of a BST".

## 6. Brute-force approach
Recompute subtree properties for every node (e.g. height at every node for balance check): O(n²).

## 7. Optimized approach
Pick the information flow:

| Question type | Technique |
|---|---|
| Needs info from children (height, size, sums) | **post-order**, return values upward |
| Needs info from ancestors (path max, running sum, bounds) | **pre-order**, pass parameters down |
| Per level (views, averages, zigzag) | **BFS** with level batching |
| Sorted order of a BST | **in-order** |
| Answer may bend through a node (diameter, max path) | return one-branch value, update global answer |

## 8. Alternative approaches
Iterative traversal with explicit stacks; Morris traversal (O(1) space); parent pointers + hashing for LCA.

## 9. Comparison of approaches

| Approach | Time | Space |
|---|---|---|
| Recursive DFS | O(n) | O(h) |
| Iterative DFS (stack) | O(n) | O(h) |
| BFS (queue) | O(n) | O(width) |
| BST search | O(h) | O(1) iterative |

h = log n for balanced trees, n for skewed trees.

## 10. Time complexity
O(n) to visit every node; O(h) for BST search/insert.

## 11. Space complexity
O(h) recursion; O(w) for BFS where w is maximum width.

## 12. Python implementation
```python
from collections import deque

def height(node):                               # post-order
    if not node:
        return 0
    return 1 + max(height(node.left), height(node.right))

def is_valid_bst(node, lo=float('-inf'), hi=float('inf')):   # pre-order bounds
    if not node:
        return True
    return lo < node.val < hi and is_valid_bst(node.left, lo, node.val) and is_valid_bst(node.right, node.val, hi)

def level_order(root):                          # BFS by levels
    out, q = [], deque([root] if root else [])
    while q:
        out.append([])
        for _ in range(len(q)):
            node = q.popleft()
            out[-1].append(node.val)
            q.extend(c for c in (node.left, node.right) if c)
    return out

def inorder(node):                              # sorted for BST
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []
```

## 13. Detailed dry run
Diameter of [1, 2, 3, 4, 5] (1 has children 2, 3; 2 has 4, 5): height(4) = height(5) = 1 → at node 2 best = 1 + 1
= 2, return 2; height(3) = 1 → at node 1 best = 2 + 1 = 3. Answer 3 edges (4 → 2 → 1 → 3).

## 14. Edge cases
Empty tree, single node, skewed tree (deep recursion), duplicate values in BSTs, negative values in path sums.

## 15. Common mistakes
- Validating a BST by only comparing parent and child.
- Confusing node count with edge count (depth vs diameter).
- Forgetting the base case for None.
- Global variables without `nonlocal` inside nested functions.

## 16. When NOT to use this approach
Very deep trees in Python (use iterative traversal); general graphs with cycles (need visited sets).

## 17. Interview tips
State whether your recursion returns info up or passes info down. For BST problems, always ask "can I use the
ordering to skip half the tree?"

## 18. Practice problems
TRE-001 to TRE-015, DPR-016.
