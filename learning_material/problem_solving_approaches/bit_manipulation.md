# Bit Manipulation

> Treat integers as arrays of bits: XOR cancels pairs, `x & (x − 1)` drops the lowest set bit, and masks test or set individual bits in O(1).

## 1. What is this approach?
Using bitwise operators `& | ^ ~ << >>` to answer questions directly from binary representations.

| Operation | Meaning |
|---|---|
| `x & 1` | is x odd? |
| `x >> k & 1` | k-th bit |
| `x | (1 << k)` | set bit k |
| `x & ~(1 << k)` | clear bit k |
| `x & (x - 1)` | drop lowest set bit |
| `x & -x` | isolate lowest set bit |
| `a ^ a = 0`, `a ^ 0 = a` | XOR cancels pairs |

## 2. Why was this approach developed?
Bit operations are single CPU instructions and allow O(1)-space tricks (finding the unique element without a hash
set), compact sets (bitmasks), and arithmetic without operators.

## 3. What type of problems require it?
Single number variants, missing number, counting bits, power of two/four, reverse bits, Hamming distance, subsets
via bitmasks, maximum XOR (with a trie), sum without `+`.

## 4. How to identify it from problem statements?
"every element appears twice except one", "without extra space", "binary representation", "without using + or −",
"bits", "XOR", subsets of ≤ 20 items.

## 5. What clues indicate this pattern?
Pairs cancelling, O(1) space demands with counting, powers of two, n ≤ 20 (bitmask enumeration).

## 6. Brute-force approach
Hash maps for counting, string conversion of binary (`bin(x).count('1')`), or loops over every bit.

## 7. Optimized approach
- **Unique element**: XOR everything.
- **Missing number**: XOR all indices and values.
- **Two unique numbers**: XOR all → `x = a ^ b`; split by a set bit of x (`x & -x`); XOR each group.
- **Appears three times except one**: count each bit position modulo 3.
- **Counting bits 0..n**: `bits[i] = bits[i >> 1] + (i & 1)`.

## 8. Alternative approaches
Hash sets / Counters (clearer, O(n) space), math (sum formula for missing number), built-ins `int.bit_count()`.

## 9. Comparison of approaches

| Problem | Hashing | Math | Bits |
|---|---|---|---|
| Single number | O(n) space | 2·sum(set) − sum | XOR, O(1) space |
| Missing number | set difference | n(n+1)/2 − sum | XOR, no overflow concern |
| Count set bits | — | — | Kernighan O(set bits) |

## 10. Time complexity
O(n) over the array; O(bits) per number (32 or 64).

## 11. Space complexity
Usually O(1).

## 12. Python implementation
```python
def single_number(nums):
    x = 0
    for v in nums:
        x ^= v
    return x

def count_bits(n):                      # Brian Kernighan
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count

def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0

def add_without_plus(a, b):             # 32-bit simulation for Python's big ints
    MASK, MAX = 0xFFFFFFFF, 0x7FFFFFFF
    while b & MASK:
        a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
    a &= MASK
    return a if a <= MAX else ~(a ^ MASK)
```

## 13. Detailed dry run
single_number([4, 1, 2, 1, 2]): 0^4 = 4, ^1 = 5, ^2 = 7, ^1 = 6, ^2 = 4 → 4.
count_bits(11 = 1011₂): 1011 → 1010 → 1000 → 0000 → 3 set bits.

## 14. Edge cases
Zero, negative numbers (Python integers are unbounded — use masks to simulate 32-bit), n = 0 for power-of-two.

## 15. Common mistakes
- Operator precedence: `x & 1 == 0` parses as `x & (1 == 0)`; write `(x & 1) == 0`.
- Infinite loops with negative numbers in Python when shifting right/adding without masks.
- Choosing a bit trick that makes the code unreadable when a hash set is acceptable.

## 16. When NOT to use this approach
When clarity matters more than O(1) space and no constraint demands it; always explain the trick.

## 17. Interview tips
Name the identity you rely on ("XOR is its own inverse") and mention the hash-set solution first as the baseline.

## 18. Practice problems
BIT-001 to BIT-012, BKT-001.
