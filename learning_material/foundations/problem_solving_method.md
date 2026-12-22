# The Problem-Solving Method

> A repeatable 8-step process for attacking ANY unfamiliar problem. This is the habit you are building — every other page plugs into it.

## Why you need a method

Most people who "know DSA" but freeze on new problems are missing a *process*, not knowledge. They read the
problem, search memory for an identical problem, and give up when they don't find one. Strong problem solvers do
something different: they **derive** the solution from the problem's structure. The workflow in this app (the 12
fields you fill for every problem) is this method made concrete.

## The 8 steps

| # | Step | What you actually do | Time (of 25 min) |
|---|------|----------------------|------------------|
| 1 | **Understand** | Restate the problem in your own words. What is the input? What exactly is returned? | 2 min |
| 2 | **Examples** | Work 2 small examples BY HAND, including one edge case. | 2 min |
| 3 | **Constraints** | Read n's limits → decide the target complexity (see *Constraints Analysis*). | 1 min |
| 4 | **Brute force** | Write down the most obvious correct solution and its complexity. Never skip this. | 2 min |
| 5 | **Find the bottleneck** | Which part of the brute force is repeated / wasted work? | 3 min |
| 6 | **Optimize** | Use a pattern to remove the bottleneck (lookup → hash map, re-summing → prefix sum, re-scanning → window/pointers, sorted → binary search, repeated subproblems → DP). | 5 min |
| 7 | **Implement** | Code it cleanly. Name variables after their meaning. | 8 min |
| 8 | **Verify** | Dry run on your examples + edge cases. State time & space. | 2 min |

## Step 5 is the heart: "Where is the waste?"

Optimization is almost always *removing repeated work* from the brute force. Ask these questions of your brute force:

| If the brute force... | ...the waste is... | ...try |
|---|---|---|
| searches for a partner/complement in an inner loop | repeated linear searches | **Hash map** lookup |
| re-sums overlapping ranges | recomputing sums | **Prefix sums** / sliding window |
| restarts the inner pointer from scratch | discarding information | **Two pointers** / **sliding window** |
| scans a sorted array linearly | ignoring order | **Binary search** |
| tries every value of the answer | linear answer search | **Binary search on answer** |
| recomputes the same recursive call | overlapping subproblems | **Memoization / DP** |
| repeatedly finds the min/max of a changing set | re-scanning | **Heap** |
| looks for the "next greater" by scanning right | re-scanning | **Monotonic stack** |
| explores all subsets/orderings | exponential search | **Backtracking with pruning**, or DP if states repeat |

## How to get unstuck (in order)

1. Solve a smaller version (n = 1, 2, 3) by hand. Look at what you did.
2. Write the brute force anyway. The optimization usually hides inside it.
3. Ask: *what would make this easy?* (If it were sorted? If I knew the answer? If I processed from the right?)
4. Change the representation: sort it, take prefix sums, build a graph, reverse it, look at the complement.
5. Use the first hint — after 15 minutes of genuine struggle. Struggle is where learning happens; endless struggle is not.

## Explaining in an interview

Narrate the same steps out loud: *"Let me restate the problem... the brute force is O(n²) because for each element
we search for its complement. The repeated work is that search, so I'll use a hash map to make it O(1)..."*
Interviewers grade your reasoning as much as your code.

## Practice

Apply this method to every problem in the bank. The workflow tab in each problem mirrors these steps — fill it in
honestly, especially *Brute-force idea* and *Why I selected that approach*.
