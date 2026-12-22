"""Linked lists: pointer rewiring, dummy heads, fast/slow pointers, merging, design.

Test inputs are plain lists; the runner builds ListNode chains for you
(arg_types) and converts returned heads back to lists (ret_type).
"""

PROBLEMS = [
    {
        "id": "LNK-001", "title": "Reverse a Linked List", "difficulty": "Easy",
        "pattern": "Linked List Manipulation", "data_structure": "Linked List",
        "prerequisites": ["Linked List"], "minutes": 15,
        "outcome": "Rewire next pointers with prev/curr/next — the most reused linked-list move.",
        "source": "Classic (LeetCode 206)",
        "description": "Reverse a singly linked list and return the new head.",
        "io": "Input: head (ListNode | None). Output: new head.",
        "constraints": "0 <= n <= 5000",
        "hints": ["Keep three pointers: prev, curr and the saved next node.", "Save curr.next BEFORE overwriting it."],
        "function": "reverse_list", "arg_types": ["linked_list"], "ret_type": "linked_list",
        "signature": "def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:",
        "tests": [[[[1, 2, 3, 4, 5]], [5, 4, 3, 2, 1]], [[[1, 2]], [2, 1]], [[[]], []]],
        "approaches": [
            {"name": "Iterative", "idea": "prev/curr walk.", "time": "O(n)", "space": "O(1)",
             "code": """def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev"""},
            {"name": "Recursive", "idea": "Reverse the rest, then hook head behind it.", "time": "O(n)", "space": "O(n) stack",
             "code": """def reverse_list(head):
    if not head or not head.next:
        return head
    new_head = reverse_list(head.next)
    head.next.next = head
    head.next = None
    return new_head"""},
        ],
        "comparison": "Iterative is O(1) space; recursion is elegant but uses the call stack (can overflow for long lists).",
        "key_insight": "Never lose the rest of the list: save next before rewiring.",
        "edge_cases": ["Empty list", "Single node"],
    },
    {
        "id": "LNK-002", "title": "Merge Two Sorted Lists", "difficulty": "Easy",
        "pattern": "Linked List Manipulation", "data_structure": "Linked List",
        "prerequisites": ["LNK-001"], "minutes": 15,
        "outcome": "Use a dummy head to avoid special-casing the first node.",
        "source": "Classic (LeetCode 21)",
        "description": "Merge two sorted linked lists into one sorted list by splicing nodes, and return its head.",
        "io": "Input: l1, l2 (ListNode | None). Output: head.",
        "constraints": "0 <= lengths <= 50",
        "hints": ["Create dummy = ListNode(); tail = dummy. Attach the smaller head each step."],
        "function": "merge_two_lists", "arg_types": ["linked_list", "linked_list"], "ret_type": "linked_list",
        "signature": "def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:",
        "tests": [[[[1, 2, 4], [1, 3, 4]], [1, 1, 2, 3, 4, 4]], [[[], []], []], [[[], [0]], [0]]],
        "approaches": [
            {"name": "Dummy head + tail pointer", "idea": "Classic merge step.", "time": "O(n + m)", "space": "O(1)",
             "code": """def merge_two_lists(l1, l2):
    dummy = tail = ListNode()
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next"""},
        ],
        "key_insight": "Dummy nodes remove 'is this the first node?' branches.",
        "edge_cases": ["One list empty"],
    },
    {
        "id": "LNK-003", "title": "Detect a Cycle", "difficulty": "Easy",
        "pattern": "Fast & Slow Pointers", "data_structure": "Linked List",
        "prerequisites": ["Linked List"], "minutes": 15,
        "outcome": "Floyd's tortoise and hare: a faster pointer must catch a slower one inside a cycle.",
        "source": "Classic (LeetCode 141)",
        "description": "Return True if the linked list has a cycle. (Tests give [values, pos] where the tail links to "
                       "index pos; -1 means no cycle.)",
        "io": "Input: head (ListNode | None). Output: bool.",
        "constraints": "0 <= n <= 10^4",
        "hints": ["A visited set works in O(n) space.", "For O(1): slow moves 1, fast moves 2. They meet iff there's a cycle."],
        "function": "has_cycle", "arg_types": ["cycle_list"],
        "signature": "def has_cycle(head: Optional[ListNode]) -> bool:",
        "tests": [[[[[3, 2, 0, -4], 1]], True], [[[[1, 2], 0]], True], [[[[1], -1]], False], [[[[], -1]], False]],
        "approaches": [
            {"name": "Visited set", "idea": "Store node identities.", "time": "O(n)", "space": "O(n)",
             "code": """def has_cycle(head):
    seen = set()
    while head:
        if head in seen:
            return True
        seen.add(head)
        head = head.next
    return False"""},
            {"name": "Floyd's fast & slow", "idea": "Fast gains one step per iteration.", "time": "O(n)", "space": "O(1)",
             "code": """def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False"""},
        ],
        "comparison": "Inside a cycle, the gap between fast and slow shrinks by 1 each step, so they must meet within "
                      "one lap. No extra memory needed.",
        "key_insight": "Relative speed turns cycle detection into a guaranteed meeting.",
        "edge_cases": ["Empty list", "Self-loop"],
    },
    {
        "id": "LNK-004", "title": "Middle of the Linked List", "difficulty": "Easy",
        "pattern": "Fast & Slow Pointers", "data_structure": "Linked List",
        "prerequisites": ["LNK-003"], "minutes": 10,
        "outcome": "Find the middle in one pass: when fast reaches the end, slow is halfway.",
        "source": "Classic (LeetCode 876)",
        "description": "Return the middle node of the list (the second middle if there are two). Tests compare the list "
                       "from the middle node onward.",
        "io": "Input: head. Output: middle node.",
        "constraints": "1 <= n <= 100",
        "hints": ["slow = slow.next, fast = fast.next.next while fast and fast.next."],
        "function": "middle_node", "arg_types": ["linked_list"], "ret_type": "linked_list",
        "signature": "def middle_node(head: Optional[ListNode]) -> Optional[ListNode]:",
        "tests": [[[[1, 2, 3, 4, 5]], [3, 4, 5]], [[[1, 2, 3, 4, 5, 6]], [4, 5, 6]], [[[1]], [1]]],
        "approaches": [
            {"name": "Count then walk", "idea": "Two passes.", "time": "O(n)", "space": "O(1)"},
            {"name": "Fast & slow", "idea": "One pass.", "time": "O(n)", "space": "O(1)",
             "code": """def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow"""},
        ],
        "key_insight": "Speed ratio 2:1 → slow ends at the halfway point.",
        "edge_cases": ["Even length"],
    },
    {
        "id": "LNK-005", "title": "Remove Nth Node From End", "difficulty": "Medium",
        "pattern": "Fast & Slow Pointers", "also": ["Two Pointers"], "data_structure": "Linked List",
        "prerequisites": ["LNK-002"], "minutes": 20,
        "outcome": "Use a fixed gap between two pointers plus a dummy head.",
        "source": "Classic (LeetCode 19)",
        "description": "Remove the n-th node from the end of the list and return the head.",
        "io": "Input: head, n (int). Output: head.",
        "constraints": "1 <= n <= length <= 30",
        "hints": ["Move `lead` n+1 steps ahead from a dummy, then move both until lead is None.", "Now `trail.next` is the node to delete."],
        "function": "remove_nth_from_end", "arg_types": ["linked_list", None], "ret_type": "linked_list",
        "signature": "def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:",
        "tests": [[[[1, 2, 3, 4, 5], 2], [1, 2, 3, 5]], [[[1], 1], []], [[[1, 2], 1], [1]], [[[1, 2], 2], [2]]],
        "approaches": [
            {"name": "Count length", "idea": "Two passes: length, then remove index L - n.", "time": "O(n)", "space": "O(1)"},
            {"name": "Gap pointers + dummy", "idea": "One pass.", "time": "O(n)", "space": "O(1)",
             "code": """def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    lead = trail = dummy
    for _ in range(n + 1):
        lead = lead.next
    while lead:
        lead, trail = lead.next, trail.next
    trail.next = trail.next.next
    return dummy.next"""},
        ],
        "key_insight": "'k-th from the end' = keep a k-node gap.",
        "edge_cases": ["Removing the head (dummy handles it)"],
    },
    {
        "id": "LNK-006", "title": "Reorder List", "difficulty": "Medium",
        "pattern": "Linked List Manipulation", "also": ["Fast & Slow Pointers"], "data_structure": "Linked List",
        "prerequisites": ["LNK-001", "LNK-004"], "minutes": 30,
        "outcome": "Compose three primitives: find middle, reverse second half, interleave.",
        "source": "Classic (LeetCode 143)",
        "description": "Reorder L0→L1→…→Ln into L0→Ln→L1→Ln-1→L2→… in place. Return the head.",
        "io": "Input: head. Output: head (same list, rewired).",
        "constraints": "1 <= n <= 5·10^4",
        "hints": ["Split at the middle.", "Reverse the second half.", "Merge alternately."],
        "function": "reorder_list", "arg_types": ["linked_list"], "ret_type": "linked_list",
        "signature": "def reorder_list(head: Optional[ListNode]) -> Optional[ListNode]:",
        "tests": [[[[1, 2, 3, 4]], [1, 4, 2, 3]], [[[1, 2, 3, 4, 5]], [1, 5, 2, 4, 3]], [[[1]], [1]]],
        "approaches": [
            {"name": "Array of nodes", "idea": "Copy nodes to a list and relink with two pointers.", "time": "O(n)", "space": "O(n)"},
            {"name": "Middle + reverse + merge", "idea": "Three O(1)-space steps.", "time": "O(n)", "space": "O(1)",
             "code": """def reorder_list(head):
    if not head or not head.next:
        return head
    slow = fast = head
    while fast.next and fast.next.next:
        slow, fast = slow.next, fast.next.next
    second, slow.next = slow.next, None
    prev = None
    while second:
        second.next, prev, second = prev, second, second.next
    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next, second.next = second, n1
        first, second = n1, n2
    return head"""},
        ],
        "key_insight": "Hard linked-list problems are usually 2-3 easy primitives chained.",
        "edge_cases": ["Length 1 or 2", "Odd vs even length"],
    },
    {
        "id": "LNK-007", "title": "Add Two Numbers as Lists", "difficulty": "Medium",
        "pattern": "Linked List Manipulation", "data_structure": "Linked List",
        "prerequisites": ["LNK-002"], "minutes": 20,
        "outcome": "Simulate column addition with a carry while building a new list.",
        "source": "Classic (LeetCode 2)",
        "description": "Two non-negative integers are stored in reverse digit order as linked lists. Return their sum "
                       "as a linked list in the same format.",
        "io": "Input: l1, l2. Output: head of the sum list.",
        "constraints": "1 <= lengths <= 100; no leading zeros except 0 itself",
        "hints": ["Loop while either list has nodes OR carry is non-zero."],
        "function": "add_two_numbers", "arg_types": ["linked_list", "linked_list"], "ret_type": "linked_list",
        "signature": "def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:",
        "tests": [[[[2, 4, 3], [5, 6, 4]], [7, 0, 8]], [[[0], [0]], [0]], [[[9, 9, 9, 9], [9, 9]], [8, 9, 0, 0, 1]]],
        "approaches": [
            {"name": "Digit-by-digit with carry", "idea": "Dummy head; carry = total // 10.", "time": "O(max(n, m))", "space": "O(max(n, m))",
             "code": """def add_two_numbers(l1, l2):
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        total = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next"""},
        ],
        "key_insight": "A final carry needs its own node.",
        "edge_cases": ["Different lengths", "Final carry"],
    },
    {
        "id": "LNK-008", "title": "Palindrome Linked List", "difficulty": "Easy",
        "pattern": "Fast & Slow Pointers", "also": ["Linked List Manipulation"], "data_structure": "Linked List",
        "prerequisites": ["LNK-001", "LNK-004"], "minutes": 20,
        "outcome": "Check symmetry in O(1) space by reversing the second half.",
        "source": "Classic (LeetCode 234)",
        "description": "Return True if the linked list reads the same forwards and backwards.",
        "io": "Input: head. Output: bool.",
        "constraints": "1 <= n <= 10^5",
        "hints": ["Copying values into a list is O(n) space.", "Find the middle, reverse the second half, compare."],
        "function": "is_palindrome_list", "arg_types": ["linked_list"],
        "signature": "def is_palindrome_list(head: Optional[ListNode]) -> bool:",
        "tests": [[[[1, 2, 2, 1]], True], [[[1, 2]], False], [[[1]], True], [[[1, 2, 3, 2, 1]], True]],
        "approaches": [
            {"name": "Copy to array", "idea": "vals == vals[::-1].", "time": "O(n)", "space": "O(n)",
             "code": """def is_palindrome_list(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    return vals == vals[::-1]"""},
            {"name": "Reverse second half", "idea": "Compare halves in place.", "time": "O(n)", "space": "O(1)",
             "code": """def is_palindrome_list(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    prev = None
    while slow:
        slow.next, prev, slow = prev, slow, slow.next
    left, right = head, prev
    while right:
        if left.val != right.val:
            return False
        left, right = left.next, right.next
    return True"""},
        ],
        "key_insight": "Linked lists lack random access — create it by reversing half.",
        "edge_cases": ["Odd length (middle ignored)"],
    },
    {
        "id": "LNK-009", "title": "Find Start of Cycle", "difficulty": "Medium",
        "pattern": "Fast & Slow Pointers", "data_structure": "Linked List",
        "prerequisites": ["LNK-003"], "minutes": 25,
        "outcome": "Understand why resetting one pointer to head after meeting finds the cycle entry.",
        "source": "Classic (LeetCode 142)",
        "description": "Return the 0-based index of the node where the cycle begins, or -1 if there is no cycle. "
                       "(Tests give [values, pos].)",
        "io": "Input: head. Output: int index of cycle start, or -1.",
        "constraints": "0 <= n <= 10^4",
        "hints": [
            "After slow and fast meet, distance(head → entry) ≡ distance(meeting point → entry) mod cycle length.",
            "Move one pointer to head; advance both one step at a time; they meet at the entry.",
        ],
        "function": "detect_cycle_start", "arg_types": ["cycle_list"],
        "signature": "def detect_cycle_start(head: Optional[ListNode]) -> int:",
        "tests": [[[[[3, 2, 0, -4], 1]], 1], [[[[1, 2], 0]], 0], [[[[1], -1]], -1], [[[[1, 2, 3, 4, 5, 6], 3]], 3]],
        "approaches": [
            {"name": "Visited map", "idea": "First repeated node is the entry.", "time": "O(n)", "space": "O(n)"},
            {"name": "Floyd phase 2", "idea": "Reset to head after meeting.", "time": "O(n)", "space": "O(1)",
             "code": """def detect_cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            break
    else:
        return -1
    ptr, idx = head, 0
    while ptr is not slow:
        ptr, slow = ptr.next, slow.next
        idx += 1
    return idx"""},
        ],
        "comparison": "If the entry is at distance a, and they meet b steps into the cycle of length c, then "
                      "2(a+b) = a+b+kc ⇒ a = kc - b. Walking a steps from the meeting point lands on the entry.",
        "key_insight": "Prove the math once; then the algorithm is obvious.",
        "edge_cases": ["Cycle at head", "No cycle"],
    },
    {
        "id": "LNK-010", "title": "Odd Even Linked List", "difficulty": "Medium",
        "pattern": "Linked List Manipulation", "data_structure": "Linked List",
        "prerequisites": ["LNK-002"], "minutes": 20,
        "outcome": "Maintain two sublists while traversing and join them at the end.",
        "source": "Classic (LeetCode 328)",
        "description": "Group all nodes at odd positions (1st, 3rd, ...) followed by nodes at even positions, keeping "
                       "relative order within each group. Return the head.",
        "io": "Input: head. Output: head.",
        "constraints": "0 <= n <= 10^4",
        "hints": ["Keep odd and even tails; remember the even head to attach at the end."],
        "function": "odd_even_list", "arg_types": ["linked_list"], "ret_type": "linked_list",
        "signature": "def odd_even_list(head: Optional[ListNode]) -> Optional[ListNode]:",
        "tests": [[[[1, 2, 3, 4, 5]], [1, 3, 5, 2, 4]], [[[2, 1, 3, 5, 6, 4, 7]], [2, 3, 6, 7, 1, 5, 4]], [[[]], []]],
        "approaches": [
            {"name": "Two interleaved chains", "idea": "odd.next = even.next; even.next = odd.next.", "time": "O(n)", "space": "O(1)",
             "code": """def odd_even_list(head):
    if not head:
        return head
    odd, even = head, head.next
    even_head = even
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = even_head
    return head"""},
        ],
        "key_insight": "Split into separate chains, then concatenate.",
        "edge_cases": ["Empty or single node"],
    },
    {
        "id": "LNK-011", "title": "Sort a Linked List", "difficulty": "Medium",
        "pattern": "Divide and Conquer", "also": ["Linked List Manipulation"], "data_structure": "Linked List",
        "prerequisites": ["LNK-002", "LNK-004", "SRT-001"], "minutes": 30,
        "outcome": "Apply merge sort to linked lists (split with fast/slow, merge with dummy).",
        "source": "Classic (LeetCode 148)",
        "description": "Sort a linked list in ascending order in O(n log n) time.",
        "io": "Input: head. Output: head of the sorted list.",
        "constraints": "0 <= n <= 5·10^4",
        "hints": ["Merge sort suits linked lists: splitting and merging need no random access."],
        "function": "sort_list", "arg_types": ["linked_list"], "ret_type": "linked_list",
        "signature": "def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:",
        "tests": [[[[4, 2, 1, 3]], [1, 2, 3, 4]], [[[-1, 5, 3, 4, 0]], [-1, 0, 3, 4, 5]], [[[]], []]],
        "approaches": [
            {"name": "Top-down merge sort", "idea": "Split at middle, sort halves, merge.", "time": "O(n log n)", "space": "O(log n)",
             "code": """def sort_list(head):
    if not head or not head.next:
        return head
    slow, fast = head, head.next
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    mid, slow.next = slow.next, None
    left, right = sort_list(head), sort_list(mid)
    dummy = tail = ListNode()
    while left and right:
        if left.val <= right.val:
            tail.next, left = left, left.next
        else:
            tail.next, right = right, right.next
        tail = tail.next
    tail.next = left or right
    return dummy.next"""},
        ],
        "key_insight": "Pick algorithms whose access pattern matches the data structure.",
        "edge_cases": ["Two nodes (fast starts at head.next to split correctly)"],
    },
    {
        "id": "LNK-012", "title": "Merge K Sorted Lists", "difficulty": "Hard",
        "pattern": "K-way Merge", "also": ["Divide and Conquer"], "data_structure": "Heap",
        "prerequisites": ["LNK-002", "Heap"], "minutes": 30,
        "outcome": "Use a min-heap of current heads, or pairwise divide-and-conquer merging.",
        "source": "Classic (LeetCode 23)",
        "description": "Merge `k` sorted linked lists into one sorted list and return its head.",
        "io": "Input: lists (list of ListNode | None). Output: head.",
        "constraints": "0 <= k <= 10^4; total nodes <= 10^4",
        "hints": ["The next node overall is the smallest among the k current heads.", "A heap gives that minimum in O(log k)."],
        "function": "merge_k_lists", "arg_types": ["linked_lists"], "ret_type": "linked_list",
        "signature": "def merge_k_lists(lists: list[Optional[ListNode]]) -> Optional[ListNode]:",
        "tests": [[[[[1, 4, 5], [1, 3, 4], [2, 6]]], [1, 1, 2, 3, 4, 4, 5, 6]], [[[]], []], [[[[]]], []]],
        "approaches": [
            {"name": "Merge one by one", "idea": "Sequentially merge into the result.", "time": "O(k·N)", "space": "O(1)"},
            {"name": "Min-heap of heads", "idea": "Push (val, idx, node); pop the min and push its next.", "time": "O(N log k)", "space": "O(k)",
             "code": """import heapq

def merge_k_lists(lists):
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next"""},
            {"name": "Divide and conquer", "idea": "Merge lists in pairs, halving k each round.", "time": "O(N log k)", "space": "O(1)"},
        ],
        "comparison": "The index i in the heap tuple breaks ties so Python never compares ListNode objects.",
        "key_insight": "K sorted sources → heap of their current fronts.",
        "edge_cases": ["Empty input", "Lists containing None"],
    },
    {
        "id": "LNK-013", "title": "Reverse Nodes in K-Groups", "difficulty": "Hard",
        "pattern": "Linked List Manipulation", "data_structure": "Linked List",
        "prerequisites": ["LNK-001"], "minutes": 40,
        "outcome": "Reverse sublists and reconnect boundaries correctly.",
        "source": "Classic (LeetCode 25)",
        "description": "Reverse the nodes of the list k at a time. If the remaining nodes are fewer than k, leave them as is.",
        "io": "Input: head, k (int). Output: head.",
        "constraints": "1 <= k <= n <= 5000",
        "hints": ["Check that k nodes exist before reversing a group.",
                  "Keep `group_prev` (the node before the group) to reconnect after reversal."],
        "function": "reverse_k_group", "arg_types": ["linked_list", None], "ret_type": "linked_list",
        "signature": "def reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]:",
        "tests": [[[[1, 2, 3, 4, 5], 2], [2, 1, 4, 3, 5]], [[[1, 2, 3, 4, 5], 3], [3, 2, 1, 4, 5]], [[[1, 2], 1], [1, 2]]],
        "approaches": [
            {"name": "Iterative group reversal", "idea": "Find kth node, reverse, reconnect.", "time": "O(n)", "space": "O(1)",
             "code": """def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy
    while True:
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next
        group_next = kth.next
        prev, curr = group_next, group_prev.next
        while curr is not group_next:
            curr.next, prev, curr = prev, curr, curr.next
        first = group_prev.next
        group_prev.next = kth
        group_prev = first"""},
        ],
        "key_insight": "Initialise prev to the node after the group so the reversed group is already connected.",
        "edge_cases": ["k = 1", "Length divisible by k"],
    },
    {
        "id": "LNK-014", "title": "LRU Cache", "difficulty": "Medium",
        "pattern": "Design", "also": ["Linked List Manipulation", "Hashing"], "data_structure": "HashMap + Doubly Linked List",
        "prerequisites": ["HashMap", "Linked List"], "minutes": 35, "kind": "design",
        "outcome": "Combine a hash map (O(1) lookup) with a doubly linked list (O(1) reorder/evict).",
        "source": "Classic (LeetCode 146)",
        "description": "Design an LRU cache with capacity: get(key) returns the value or -1; put(key, value) inserts or "
                       "updates and, if over capacity, evicts the least recently used key. Both O(1).",
        "io": "Class LRUCache(capacity) with get(key) -> int and put(key, value) -> None.",
        "constraints": "1 <= capacity <= 3000",
        "hints": ["Recency order needs O(1) move-to-front and remove-from-back → doubly linked list.",
                  "Python shortcut: collections.OrderedDict with move_to_end and popitem(last=False)."],
        "function": "LRUCache",
        "signature": "class LRUCache:\n    def __init__(self, capacity: int):\n    def get(self, key: int) -> int:\n    def put(self, key: int, value: int) -> None:",
        "tests": [[["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
                   [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]], [None, None, None, 1, None, -1, None, -1, 3, 4]]],
        "approaches": [
            {"name": "OrderedDict", "idea": "Built-in ordered hash map.", "time": "O(1)", "space": "O(capacity)",
             "code": """from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.cap:
            self.data.popitem(last=False)"""},
            {"name": "Hash map + doubly linked list", "idea": "What OrderedDict does internally.", "time": "O(1)", "space": "O(capacity)",
             "code": """class _Node:
    __slots__ = ('key', 'val', 'prev', 'next')

    def __init__(self, key=0, val=0):
        self.key, self.val, self.prev, self.next = key, val, None, None


class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}
        self.head, self.tail = _Node(), _Node()      # sentinels
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_front(self, node):
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        node = self.map.get(key)
        if not node:
            return -1
        self._remove(node)
        self._add_front(node)
        return node.val

    def put(self, key, value):
        if key in self.map:
            self._remove(self.map[key])
        node = _Node(key, value)
        self.map[key] = node
        self._add_front(node)
        if len(self.map) > self.cap:
            lru = self.tail.prev
            self._remove(lru)
            del self.map[lru.key]"""},
        ],
        "comparison": "Interviewers often want the manual version to see you combine structures. Sentinel nodes remove "
                      "all null checks.",
        "key_insight": "When one structure can't give every operation in O(1), combine two.",
        "edge_cases": ["Updating an existing key refreshes recency", "Capacity 1"],
    },
]
