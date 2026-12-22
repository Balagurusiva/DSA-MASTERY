"""Helper types available to every solution you write in the practice editor.

`ListNode`, `TreeNode` and the usual imports (collections, heapq, bisect,
math, functools, itertools, typing) are pre-loaded, exactly like an
interview platform. The builders convert plain lists used in test cases into
linked structures and back.
"""
from __future__ import annotations

from collections import deque
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:  # helpful when you print() while debugging
        vals, node, seen = [], self, set()
        while node and id(node) not in seen and len(vals) < 50:
            seen.add(id(node))
            vals.append(str(node.val))
            node = node.next
        return "ListNode(" + " -> ".join(vals) + ")"


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


def build_linked_list(values) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for v in values or []:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def linked_list_to_list(head, limit: int = 10_000) -> list:
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
        if len(out) > limit:
            raise ValueError("Linked list looks cyclic (more than 10,000 nodes).")
    return out


def build_cycle_list(spec) -> Optional[ListNode]:
    """spec = [values, pos]: tail links to node at index pos (-1 = no cycle)."""
    values, pos = spec
    head = build_linked_list(values)
    if pos is None or pos < 0 or head is None:
        return head
    nodes, node = [], head
    while node:
        nodes.append(node)
        node = node.next
    nodes[-1].next = nodes[pos]
    return head


def build_tree(values) -> Optional[TreeNode]:
    """Build from LeetCode-style level order list, e.g. [3, 9, 20, None, None, 15, 7]."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root) -> list:
    """Level order with None gaps, trailing Nones trimmed."""
    if root is None:
        return []
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


ARG_BUILDERS = {
    "linked_list": build_linked_list,
    "cycle_list": build_cycle_list,
    "tree": build_tree,
    "linked_lists": lambda lists: [build_linked_list(x) for x in lists],
}

RETURN_CONVERTERS = {
    "linked_list": linked_list_to_list,
    "tree": tree_to_list,
}

PRELUDE = """
import collections, heapq, bisect, math, functools, itertools, string, random, re
from collections import deque, Counter, defaultdict, OrderedDict
from heapq import heappush, heappop, heapify, nlargest, nsmallest
from bisect import bisect_left, bisect_right, insort
from functools import lru_cache, cache, reduce
from itertools import accumulate, combinations, permutations, product
from math import inf
from typing import List, Optional, Dict, Set, Tuple
from core.dsa_helpers import ListNode, TreeNode
"""
