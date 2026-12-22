# Tree DP

> Compute answers bottom-up in post-order: each node combines the results its children return, often returning several values at once.

## 1. What is this approach?
A DFS where each call returns a small summary of its subtree (height, best path, "robbed/not robbed" pair). The
parent combines children's summaries. A separate global variable often records answers that **bend** through a node
and therefore can't be returned upward.

## 2. Why was this approach developed?
Many tree questions ask for an optimum over all subtrees or paths. Recomputing per node is O(n²); post-order
combination visits each node once: O(n).

## 3. What type of problems require it?
Diameter, maximum path sum, house robber on a tree, balanced tree check, longest univalue path, binary tree cameras,
count subtrees with property.

## 4. How to identify it from problem statements?
A tree plus an optimisation over paths/subsets, where a node's choice constrains its children (e.g., can't take
adjacent nodes).

## 5. What clues indicate this pattern?
"maximum path sum", "longest path between any two nodes", "cannot choose both parent and child", "minimum cameras".

## 6. Brute-force approach
For every node, recompute heights or try every subset of nodes: O(n²) or O(2ⁿ).

## 7. Optimized approach
1. Decide what each call **returns** to its parent (must be extendable upward: a single downward chain, or a
   pair of options).
2. Decide what each node **records globally** (the best answer passing through it, using both children).
3. Post-order: process children first.

House robber on a tree returns `(rob_this, skip_this)`:
- `rob = node.val + left.skip + right.skip`
- `skip = max(left) + max(right)`

## 8. Alternative approaches
Memoizing on nodes (dict node → answer) — works but slower and clumsier than returning tuples.

## 9. Comparison of approaches

| Approach | Time | Space |
|---|---|---|
| Recompute per node | O(n²) | O(h) |
| Memo dict on (node, flag) | O(n) | O(n) |
| Post-order returning tuples | O(n) | O(h) |

## 10. Time complexity
O(n).

## 11. Space complexity
O(h) recursion depth (h = n for a skewed tree).

## 12. Python implementation
```python
def rob_tree(root):
    def dfs(node):
        if not node:
            return (0, 0)                  # (rob, skip)
        l, r = dfs(node.left), dfs(node.right)
        rob = node.val + l[1] + r[1]
        skip = max(l) + max(r)
        return (rob, skip)
    return max(dfs(root))

def max_path_sum(root):
    best = float('-inf')
    def gain(node):                        # best downward chain starting at node
        nonlocal best
        if not node:
            return 0
        left = max(gain(node.left), 0)     # drop negative branches
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)   # path bending here
        return node.val + max(left, right)          # only one side extends upward
    gain(root)
    return best
```

## 13. Detailed dry run
Tree [3, 2, 3, None, 3, None, 1]: leaves 3 → (3, 0), 1 → (1, 0). Node 2: rob = 2 + 0 = 2, skip = 3 → (2, 3).
Node 3 (right): rob = 3 + 0 = 3, skip = 1 → (3, 1). Root: rob = 3 + 3 + 1 = 7, skip = 3 + 3 = 6 → answer 7.

## 14. Edge cases
Single node, all negative values (max path sum must still pick one node), skewed trees (recursion depth).

## 15. Common mistakes
- Returning the bent path (left + node + right) upward — a parent can't extend it.
- Initialising the global best to 0 when all values are negative.
- Forgetting `nonlocal`.

## 16. When NOT to use this approach
Questions about levels (BFS), or a single root-to-leaf property that a simple DFS with parameters handles.

## 17. Interview tips
Say clearly: "this function returns X to its parent; the global records Y." That separation is the whole trick.

## 18. Practice problems
DPR-016, TRE-005, TRE-006, TRE-014.
