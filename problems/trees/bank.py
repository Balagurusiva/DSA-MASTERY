"""Trees: DFS (pre/in/post-order), BFS by levels, BST properties, path problems.

Trees are given as level-order lists with None for missing children,
e.g. [3, 9, 20, None, None, 15, 7]. The runner builds TreeNode objects for you.
"""

PROBLEMS = [
    {
        "id": "TRE-001", "title": "Maximum Depth of Binary Tree", "difficulty": "Easy",
        "pattern": "Tree DFS", "also": ["Tree BFS"], "data_structure": "Binary Tree",
        "prerequisites": ["Recursion", "Trees"], "minutes": 10,
        "outcome": "Write the canonical post-order recursion: answer = combine(left answer, right answer).",
        "source": "Classic (LeetCode 104)",
        "description": "Return the number of nodes on the longest root-to-leaf path.",
        "io": "Input: root (TreeNode | None). Output: int.",
        "constraints": "0 <= nodes <= 10^4",
        "hints": ["depth(node) = 1 + max(depth(left), depth(right)); depth(None) = 0."],
        "function": "max_depth", "arg_types": ["tree"],
        "signature": "def max_depth(root: Optional[TreeNode]) -> int:",
        "tests": [[[[3, 9, 20, None, None, 15, 7]], 3], [[[1, None, 2]], 2], [[[]], 0]],
        "approaches": [
            {"name": "Recursive DFS", "idea": "Post-order combine.", "time": "O(n)", "space": "O(h)",
             "code": """def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))"""},
            {"name": "BFS level count", "idea": "Count levels with a queue.", "time": "O(n)", "space": "O(width)",
             "code": """from collections import deque

def max_depth(root):
    if not root:
        return 0
    q, depth = deque([root]), 0
    while q:
        depth += 1
        for _ in range(len(q)):
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return depth"""},
        ],
        "key_insight": "Most tree problems: solve for children, combine at the parent.",
        "edge_cases": ["Empty tree", "Skewed tree (deep recursion)"],
    },
    {
        "id": "TRE-002", "title": "Invert Binary Tree", "difficulty": "Easy",
        "pattern": "Tree DFS", "data_structure": "Binary Tree",
        "prerequisites": ["TRE-001"], "minutes": 10,
        "outcome": "Transform a tree recursively by swapping children.",
        "source": "Classic (LeetCode 226)",
        "description": "Mirror the tree: swap every node's left and right children. Return the root.",
        "io": "Input: root. Output: root of the inverted tree.",
        "constraints": "0 <= nodes <= 100",
        "hints": ["Swap the children, then invert each subtree (any traversal order works)."],
        "function": "invert_tree", "arg_types": ["tree"], "ret_type": "tree",
        "signature": "def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:",
        "tests": [[[[4, 2, 7, 1, 3, 6, 9]], [4, 7, 2, 9, 6, 3, 1]], [[[2, 1, 3]], [2, 3, 1]], [[[]], []]],
        "approaches": [
            {"name": "Recursive swap", "idea": "Swap then recurse.", "time": "O(n)", "space": "O(h)",
             "code": """def invert_tree(root):
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root"""},
        ],
        "key_insight": "Apply the operation at a node and trust recursion for subtrees.",
        "edge_cases": ["Empty tree"],
    },
    {
        "id": "TRE-003", "title": "Same Tree", "difficulty": "Easy",
        "pattern": "Tree DFS", "data_structure": "Binary Tree",
        "prerequisites": ["TRE-001"], "minutes": 10,
        "outcome": "Recurse over two trees in lockstep.",
        "source": "Classic (LeetCode 100)",
        "description": "Return True if two binary trees are structurally identical with equal node values.",
        "io": "Input: p, q (TreeNode | None). Output: bool.",
        "constraints": "0 <= nodes <= 100",
        "hints": ["Both None → True. One None → False. Otherwise compare values and recurse."],
        "function": "is_same_tree", "arg_types": ["tree", "tree"],
        "signature": "def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:",
        "tests": [[[[1, 2, 3], [1, 2, 3]], True], [[[1, 2], [1, None, 2]], False], [[[1, 2, 1], [1, 1, 2]], False], [[[], []], True]],
        "approaches": [
            {"name": "Lockstep recursion", "idea": "Compare node, then both subtrees.", "time": "O(n)", "space": "O(h)",
             "code": """def is_same_tree(p, q):
    if not p or not q:
        return p is q
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)"""},
        ],
        "key_insight": "Base cases handle the None combinations.",
        "edge_cases": ["Both empty", "Different shapes, same values"],
    },
    {
        "id": "TRE-004", "title": "Level Order Traversal", "difficulty": "Medium",
        "pattern": "Tree BFS", "data_structure": "Queue",
        "prerequisites": ["Queue", "Trees"], "minutes": 15,
        "outcome": "Process a BFS queue level by level using the current queue length.",
        "source": "Classic (LeetCode 102)",
        "description": "Return the node values level by level, left to right.",
        "io": "Input: root. Output: list[list[int]].",
        "constraints": "0 <= nodes <= 2000",
        "hints": ["At the start of each level, len(queue) is exactly the number of nodes on that level."],
        "function": "level_order", "arg_types": ["tree"],
        "signature": "def level_order(root: Optional[TreeNode]) -> list[list[int]]:",
        "tests": [[[[3, 9, 20, None, None, 15, 7]], [[3], [9, 20], [15, 7]]], [[[1]], [[1]]], [[[]], []]],
        "approaches": [
            {"name": "BFS with level batching", "idea": "Pop exactly len(q) nodes per level.", "time": "O(n)", "space": "O(width)",
             "code": """from collections import deque

def level_order(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        out.append(level)
    return out"""},
            {"name": "DFS with depth index", "idea": "Append to out[depth].", "time": "O(n)", "space": "O(h)"},
        ],
        "key_insight": "Level-wise questions → BFS with level batching.",
        "edge_cases": ["Empty tree"],
    },
    {
        "id": "TRE-005", "title": "Diameter of Binary Tree", "difficulty": "Easy",
        "pattern": "Tree DFS", "also": ["Tree DP"], "data_structure": "Binary Tree",
        "prerequisites": ["TRE-001"], "minutes": 20,
        "outcome": "Return one value (height) while updating another global answer (diameter).",
        "source": "Classic (LeetCode 543)",
        "description": "Return the number of EDGES on the longest path between any two nodes (it need not pass through the root).",
        "io": "Input: root. Output: int.",
        "constraints": "1 <= nodes <= 10^4",
        "hints": ["The longest path through a node = height(left) + height(right).",
                  "Compute heights recursively and update a best-so-far at every node."],
        "function": "diameter_of_binary_tree", "arg_types": ["tree"],
        "signature": "def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:",
        "tests": [[[[1, 2, 3, 4, 5]], 3], [[[1, 2]], 1], [[[1, 2, None, 3, 4, 5, None, None, 6]], 4]],
        "approaches": [
            {"name": "Height for every node", "idea": "Recompute heights at each node.", "time": "O(n²)", "space": "O(h)"},
            {"name": "Single DFS returning height", "idea": "Update diameter as a side effect.", "time": "O(n)", "space": "O(h)",
             "code": """def diameter_of_binary_tree(root):
    best = 0

    def height(node):
        nonlocal best
        if not node:
            return 0
        l, r = height(node.left), height(node.right)
        best = max(best, l + r)
        return 1 + max(l, r)

    height(root)
    return best"""},
        ],
        "comparison": "What the recursion RETURNS (height, for the parent) differs from what we WANT (diameter). "
                      "Track the answer separately — a key tree-DP idea.",
        "key_insight": "Return what the parent needs; record the answer on the side.",
        "edge_cases": ["Path not through root", "Single node"],
    },
    {
        "id": "TRE-006", "title": "Balanced Binary Tree Check", "difficulty": "Easy",
        "pattern": "Tree DFS", "data_structure": "Binary Tree",
        "prerequisites": ["TRE-005"], "minutes": 15,
        "outcome": "Use a sentinel return value (-1) to propagate failure upward in one pass.",
        "source": "Classic (LeetCode 110)",
        "description": "Return True if, for every node, the heights of its two subtrees differ by at most 1.",
        "io": "Input: root. Output: bool.",
        "constraints": "0 <= nodes <= 5000",
        "hints": ["Return -1 from height() when a subtree is unbalanced; stop early."],
        "function": "is_balanced", "arg_types": ["tree"],
        "signature": "def is_balanced(root: Optional[TreeNode]) -> bool:",
        "tests": [[[[3, 9, 20, None, None, 15, 7]], True], [[[1, 2, 2, 3, 3, None, None, 4, 4]], False], [[[]], True]],
        "approaches": [
            {"name": "Top-down height checks", "idea": "Recompute heights per node.", "time": "O(n²)", "space": "O(h)"},
            {"name": "Bottom-up with sentinel", "idea": "Height or -1.", "time": "O(n)", "space": "O(h)",
             "code": """def is_balanced(root):
    def height(node):
        if not node:
            return 0
        l = height(node.left)
        if l < 0:
            return -1
        r = height(node.right)
        if r < 0 or abs(l - r) > 1:
            return -1
        return 1 + max(l, r)
    return height(root) >= 0"""},
        ],
        "key_insight": "Bottom-up recursion avoids recomputing subtree information.",
        "edge_cases": ["Empty tree is balanced"],
    },
    {
        "id": "TRE-007", "title": "Validate Binary Search Tree", "difficulty": "Medium",
        "pattern": "BST", "also": ["Tree DFS"], "data_structure": "BST",
        "prerequisites": ["BST"], "minutes": 20,
        "outcome": "Pass value bounds down the recursion; checking only parent-child is wrong.",
        "source": "Classic (LeetCode 98)",
        "description": "Return True if the tree is a valid BST: every node's left subtree has strictly smaller values and "
                       "right subtree strictly larger values.",
        "io": "Input: root. Output: bool.",
        "constraints": "1 <= nodes <= 10^4",
        "hints": ["[5, 4, 6, None, None, 3, 7] is invalid even though each parent-child pair looks fine.",
                  "Each node must lie in (low, high) inherited from its ancestors."],
        "function": "is_valid_bst", "arg_types": ["tree"],
        "signature": "def is_valid_bst(root: Optional[TreeNode]) -> bool:",
        "tests": [[[[2, 1, 3]], True], [[[5, 1, 4, None, None, 3, 6]], False], [[[5, 4, 6, None, None, 3, 7]], False], [[[2, 2, 2]], False]],
        "approaches": [
            {"name": "Bounds recursion", "idea": "Tighten (low, high) going down.", "time": "O(n)", "space": "O(h)",
             "code": """def is_valid_bst(root):
    def ok(node, low, high):
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return ok(node.left, low, node.val) and ok(node.right, node.val, high)
    return ok(root, float('-inf'), float('inf'))"""},
            {"name": "In-order must be strictly increasing", "idea": "Compare with previous visited value.", "time": "O(n)", "space": "O(h)"},
        ],
        "key_insight": "BST property is about whole subtrees — carry constraints from ancestors.",
        "edge_cases": ["Duplicates", "Deep violations"],
    },
    {
        "id": "TRE-008", "title": "Lowest Common Ancestor in a BST", "difficulty": "Medium",
        "pattern": "BST", "data_structure": "BST",
        "prerequisites": ["TRE-007"], "minutes": 15,
        "outcome": "Use BST ordering to walk down toward the split point.",
        "source": "Classic (LeetCode 235)",
        "description": "Given a BST and two values p and q present in it, return the VALUE of their lowest common ancestor.",
        "io": "Input: root, p (int), q (int). Output: int.",
        "constraints": "2 <= nodes <= 10^5; values unique",
        "hints": ["If both are smaller than node, go left; both larger, go right; otherwise node is the split."],
        "function": "lowest_common_ancestor_bst", "arg_types": ["tree", None, None],
        "signature": "def lowest_common_ancestor_bst(root: Optional[TreeNode], p: int, q: int) -> int:",
        "tests": [[[[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8], 6], [[[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4], 2], [[[2, 1], 2, 1], 2]],
        "approaches": [
            {"name": "Iterative walk", "idea": "Follow the side containing both.", "time": "O(h)", "space": "O(1)",
             "code": """def lowest_common_ancestor_bst(root, p, q):
    node = root
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val"""},
        ],
        "key_insight": "BST order tells you which side to search — no need to explore both.",
        "edge_cases": ["One node is ancestor of the other"],
    },
    {
        "id": "TRE-009", "title": "Kth Smallest in a BST", "difficulty": "Medium",
        "pattern": "BST", "also": ["Tree DFS"], "data_structure": "BST",
        "prerequisites": ["TRE-007"], "minutes": 15,
        "outcome": "In-order traversal of a BST yields sorted order; stop early at k.",
        "source": "Classic (LeetCode 230)",
        "description": "Return the k-th smallest value (1-indexed) in a BST.",
        "io": "Input: root, k (int). Output: int.",
        "constraints": "1 <= k <= nodes <= 10^4",
        "hints": ["Iterative in-order with a stack lets you stop as soon as you pop the k-th node."],
        "function": "kth_smallest", "arg_types": ["tree", None],
        "signature": "def kth_smallest(root: Optional[TreeNode], k: int) -> int:",
        "tests": [[[[3, 1, 4, None, 2], 1], 1], [[[5, 3, 6, 2, 4, None, None, 1], 3], 3], [[[1], 1], 1]],
        "approaches": [
            {"name": "Iterative in-order", "idea": "Stack-based traversal with early exit.", "time": "O(h + k)", "space": "O(h)",
             "code": """def kth_smallest(root, k):
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right"""},
        ],
        "key_insight": "In-order on a BST = sorted sequence.",
        "edge_cases": ["k = 1", "Skewed tree"],
    },
    {
        "id": "TRE-010", "title": "Right Side View", "difficulty": "Medium",
        "pattern": "Tree BFS", "also": ["Tree DFS"], "data_structure": "Queue",
        "prerequisites": ["TRE-004"], "minutes": 15,
        "outcome": "Pick the last node of each BFS level (or DFS right-first with depth).",
        "source": "Classic (LeetCode 199)",
        "description": "Return the values visible when looking at the tree from the right side, top to bottom.",
        "io": "Input: root. Output: list[int].",
        "constraints": "0 <= nodes <= 100",
        "hints": ["The visible node is the last node of each level."],
        "function": "right_side_view", "arg_types": ["tree"],
        "signature": "def right_side_view(root: Optional[TreeNode]) -> list[int]:",
        "tests": [[[[1, 2, 3, None, 5, None, 4]], [1, 3, 4]], [[[1, None, 3]], [1, 3]], [[[]], []], [[[1, 2, 3, 4]], [1, 3, 4]]],
        "approaches": [
            {"name": "BFS last per level", "idea": "Record the final node of each batch.", "time": "O(n)", "space": "O(width)",
             "code": """from collections import deque

def right_side_view(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        for i in range(len(q)):
            node = q.popleft()
            if i == 0:
                first = node
            if node.right:
                q.append(node.right)
            if node.left:
                q.append(node.left)
        out.append(first.val)
    return out"""},
        ],
        "key_insight": "Enqueue right child first so the first node of each level is the visible one.",
        "edge_cases": ["Left subtree deeper than right"],
    },
    {
        "id": "TRE-011", "title": "All Root-to-Leaf Paths With Sum", "difficulty": "Medium",
        "pattern": "Tree DFS", "also": ["Backtracking"], "data_structure": "Binary Tree",
        "prerequisites": ["TRE-001", "BKT-001"], "minutes": 20,
        "outcome": "Backtracking on trees: maintain the current path and undo on return.",
        "source": "Classic (LeetCode 113 - Path Sum II)",
        "description": "Return all root-to-leaf paths whose node values sum to `target`.",
        "io": "Input: root, target (int). Output: list of paths.",
        "constraints": "0 <= nodes <= 5000",
        "hints": ["Append node, recurse into children, pop node. Record at leaves only."],
        "function": "path_sum", "arg_types": ["tree", None],
        "signature": "def path_sum(root: Optional[TreeNode], target: int) -> list[list[int]]:",
        "tests": [[[[5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], 22], [[5, 4, 11, 2], [5, 8, 4, 5]]], [[[1, 2, 3], 5], []], [[[1, 2], 0], []]],
        "approaches": [
            {"name": "DFS with path backtracking", "idea": "Shared path list.", "time": "O(n·h)", "space": "O(h)",
             "code": """def path_sum(root, target):
    out, path = [], []

    def dfs(node, remaining):
        if not node:
            return
        path.append(node.val)
        remaining -= node.val
        if not node.left and not node.right and remaining == 0:
            out.append(path[:])
        dfs(node.left, remaining)
        dfs(node.right, remaining)
        path.pop()

    dfs(root, target)
    return out"""},
        ],
        "key_insight": "Root-to-leaf paths = DFS + backtracking path.",
        "edge_cases": ["Negative values (can't prune early)", "Leaf definition"],
    },
    {
        "id": "TRE-012", "title": "Build Tree From Preorder and Inorder", "difficulty": "Medium",
        "pattern": "Divide and Conquer", "also": ["Tree DFS", "Hashing"], "data_structure": "Binary Tree",
        "prerequisites": ["Traversals", "HashMap"], "minutes": 30,
        "outcome": "Use the root from preorder to split inorder into subtrees.",
        "source": "Classic (LeetCode 105)",
        "description": "Given preorder and inorder traversals of a tree with unique values, reconstruct and return the tree.",
        "io": "Input: preorder, inorder (list[int]). Output: root.",
        "constraints": "1 <= n <= 3000; unique values",
        "hints": ["preorder[0] is the root. Its position in inorder splits left and right subtrees.",
                  "Store inorder indices in a dict to avoid O(n) searches."],
        "function": "build_tree", "ret_type": "tree",
        "signature": "def build_tree(preorder: list[int], inorder: list[int]) -> Optional[TreeNode]:",
        "tests": [[[[3, 9, 20, 15, 7], [9, 3, 15, 20, 7]], [3, 9, 20, None, None, 15, 7]], [[[-1], [-1]], [-1]], [[[1, 2, 3], [3, 2, 1]], [1, 2, None, 3]]],
        "approaches": [
            {"name": "Recursive with slicing", "idea": "Simple but O(n²) due to slicing and index().", "time": "O(n²)", "space": "O(n²)"},
            {"name": "Recursive with index map", "idea": "Consume preorder with a pointer; split inorder by bounds.", "time": "O(n)", "space": "O(n)",
             "code": """def build_tree(preorder, inorder):
    pos = {v: i for i, v in enumerate(inorder)}
    it = iter(preorder)

    def build(lo, hi):
        if lo > hi:
            return None
        val = next(it)
        node = TreeNode(val)
        mid = pos[val]
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(inorder) - 1)"""},
        ],
        "key_insight": "Preorder tells WHO the root is; inorder tells WHAT goes left and right.",
        "edge_cases": ["Skewed trees"],
    },
    {
        "id": "TRE-013", "title": "Lowest Common Ancestor in a Binary Tree", "difficulty": "Medium",
        "pattern": "Tree DFS", "data_structure": "Binary Tree",
        "prerequisites": ["TRE-008"], "minutes": 25,
        "outcome": "Return found nodes upward; the first node receiving both is the LCA.",
        "source": "Classic (LeetCode 236)",
        "description": "Given a binary tree (not a BST) and two values p and q that exist in it, return the VALUE of their LCA.",
        "io": "Input: root, p (int), q (int). Output: int.",
        "constraints": "2 <= nodes <= 10^5; unique values",
        "hints": ["If a node is p or q, return it. Otherwise ask both subtrees.",
                  "If both sides return something, this node is the LCA."],
        "function": "lowest_common_ancestor", "arg_types": ["tree", None, None],
        "signature": "def lowest_common_ancestor(root: Optional[TreeNode], p: int, q: int) -> int:",
        "tests": [[[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1], 3], [[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4], 5], [[[1, 2], 1, 2], 1]],
        "approaches": [
            {"name": "Store root paths", "idea": "Find both paths and compare prefixes.", "time": "O(n)", "space": "O(n)"},
            {"name": "Single post-order DFS", "idea": "Bubble up found nodes.", "time": "O(n)", "space": "O(h)",
             "code": """def lowest_common_ancestor(root, p, q):
    def dfs(node):
        if not node or node.val in (p, q):
            return node
        left, right = dfs(node.left), dfs(node.right)
        if left and right:
            return node
        return left or right
    return dfs(root).val"""},
        ],
        "key_insight": "The LCA is the first node where the two searches meet.",
        "edge_cases": ["One node is the ancestor of the other"],
    },
    {
        "id": "TRE-014", "title": "Binary Tree Maximum Path Sum", "difficulty": "Hard",
        "pattern": "Tree DP", "also": ["Tree DFS"], "data_structure": "Binary Tree",
        "prerequisites": ["TRE-005"], "minutes": 35,
        "outcome": "Distinguish 'best path through node' (answer) from 'best downward path' (return value).",
        "source": "Classic (LeetCode 124)",
        "description": "A path is any sequence of connected nodes (each used at most once), not necessarily through the "
                       "root. Return the maximum path sum. Values may be negative.",
        "io": "Input: root. Output: int.",
        "constraints": "1 <= nodes <= 3·10^4; -1000 <= val <= 1000",
        "hints": ["A downward path from node can use at most one child.",
                  "Ignore negative child contributions: max(0, gain(child)).",
                  "Path bending at node = node.val + left_gain + right_gain."],
        "function": "max_path_sum", "arg_types": ["tree"],
        "signature": "def max_path_sum(root: Optional[TreeNode]) -> int:",
        "tests": [[[[1, 2, 3]], 6], [[[-10, 9, 20, None, None, 15, 7]], 42], [[[-3]], -3], [[[2, -1]], 2]],
        "approaches": [
            {"name": "Post-order gains", "idea": "Return single-branch gain; update global with both branches.", "time": "O(n)", "space": "O(h)",
             "code": """def max_path_sum(root):
    best = float('-inf')

    def gain(node):
        nonlocal best
        if not node:
            return 0
        left = max(gain(node.left), 0)
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)
        return node.val + max(left, right)

    gain(root)
    return best"""},
        ],
        "comparison": "Same shape as diameter: the parent needs a one-branch value; the answer may bend at the node.",
        "key_insight": "Clamp negative contributions to zero — you can always choose not to extend.",
        "edge_cases": ["All negative values", "Single node"],
    },
    {
        "id": "TRE-015", "title": "Count Good Nodes", "difficulty": "Medium",
        "pattern": "Tree DFS", "data_structure": "Binary Tree",
        "prerequisites": ["TRE-001"], "minutes": 15,
        "outcome": "Pass information DOWN the tree (pre-order state) instead of up.",
        "source": "Classic (LeetCode 1448)",
        "description": "A node X is good if no node on the path from the root to X has a value greater than X. Return "
                       "the number of good nodes.",
        "io": "Input: root. Output: int.",
        "constraints": "1 <= nodes <= 10^5",
        "hints": ["Carry the maximum value seen so far on the path."],
        "function": "good_nodes", "arg_types": ["tree"],
        "signature": "def good_nodes(root: Optional[TreeNode]) -> int:",
        "tests": [[[[3, 1, 4, 3, None, 1, 5]], 4], [[[3, 3, None, 4, 2]], 3], [[[1]], 1]],
        "approaches": [
            {"name": "DFS with path max", "idea": "Top-down state.", "time": "O(n)", "space": "O(h)",
             "code": """def good_nodes(root):
    def dfs(node, best):
        if not node:
            return 0
        good = 1 if node.val >= best else 0
        best = max(best, node.val)
        return good + dfs(node.left, best) + dfs(node.right, best)
    return dfs(root, root.val)"""},
        ],
        "key_insight": "Top-down parameters for path-dependent conditions; bottom-up returns for subtree summaries.",
        "edge_cases": ["Equal values count as good"],
    },
]
