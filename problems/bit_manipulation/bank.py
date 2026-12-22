"""Bit manipulation: XOR tricks, masks, counting bits, Python's unbounded integers."""

PROBLEMS = [
    {
        "id": "BIT-001", "title": "Single Number", "difficulty": "Easy",
        "pattern": "Bit Manipulation", "also": ["Hashing"], "data_structure": "Integer",
        "prerequisites": ["Binary numbers"], "minutes": 10,
        "outcome": "Use XOR's self-cancelling property (a ^ a = 0).",
        "source": "Classic (LeetCode 136)",
        "description": "Every element of `nums` appears twice except one. Return the single one in O(n) time and O(1) space.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 3·10^4",
        "hints": ["XOR is commutative and associative; x ^ x = 0 and x ^ 0 = x."],
        "function": "single_number",
        "signature": "def single_number(nums: list[int]) -> int:",
        "tests": [[[[2, 2, 1]], 1], [[[4, 1, 2, 1, 2]], 4], [[[1]], 1], [[[-3, 5, 5]], -3]],
        "approaches": [
            {"name": "Hash counts", "idea": "Count and find count 1.", "time": "O(n)", "space": "O(n)"},
            {"name": "XOR all", "idea": "Pairs cancel.", "time": "O(n)", "space": "O(1)",
             "code": """from functools import reduce
from operator import xor

def single_number(nums):
    return reduce(xor, nums)"""},
        ],
        "key_insight": "XOR = addition without carry mod 2; pairs vanish.",
        "edge_cases": ["Negative numbers"],
    },
    {
        "id": "BIT-002", "title": "Count Set Bits", "difficulty": "Easy",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["Binary numbers"], "minutes": 10,
        "outcome": "Brian Kernighan's trick: n & (n - 1) clears the lowest set bit.",
        "source": "Classic (LeetCode 191 - Number of 1 Bits)",
        "description": "Return the number of '1' bits in the binary representation of non-negative integer n.",
        "io": "Input: n (int). Output: int.",
        "constraints": "0 <= n <= 2^31 - 1",
        "hints": ["n & (n - 1) removes exactly one set bit."],
        "function": "hamming_weight",
        "signature": "def hamming_weight(n: int) -> int:",
        "tests": [[[11], 3], [[128], 1], [[2147483645], 30], [[0], 0]],
        "approaches": [
            {"name": "Check each bit", "idea": "n & 1 then shift.", "time": "O(32)", "space": "O(1)"},
            {"name": "Kernighan", "idea": "Loop once per set bit.", "time": "O(popcount)", "space": "O(1)",
             "code": """def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count"""},
        ],
        "key_insight": "n - 1 flips the lowest set bit and everything below it.",
        "edge_cases": ["n = 0"],
    },
    {
        "id": "BIT-003", "title": "Counting Bits for 0..n", "difficulty": "Easy",
        "pattern": "Bit Manipulation", "also": ["1D DP"], "data_structure": "Array",
        "prerequisites": ["BIT-002"], "minutes": 15,
        "outcome": "DP over integers: bits(i) = bits(i >> 1) + (i & 1).",
        "source": "Classic (LeetCode 338)",
        "description": "Return a list ans of length n + 1 where ans[i] is the number of 1 bits in i.",
        "io": "Input: n (int). Output: list[int].",
        "constraints": "0 <= n <= 10^5",
        "hints": ["i >> 1 is a smaller number you've already solved."],
        "function": "count_bits",
        "signature": "def count_bits(n: int) -> list[int]:",
        "tests": [[[2], [0, 1, 1]], [[5], [0, 1, 1, 2, 1, 2]], [[0], [0]]],
        "approaches": [
            {"name": "Popcount each", "idea": "O(log i) each.", "time": "O(n log n)", "space": "O(n)"},
            {"name": "DP on shifting", "idea": "Reuse ans[i >> 1].", "time": "O(n)", "space": "O(n)",
             "code": """def count_bits(n):
    ans = [0] * (n + 1)
    for i in range(1, n + 1):
        ans[i] = ans[i >> 1] + (i & 1)
    return ans"""},
        ],
        "key_insight": "Integers have recursive structure too: i = 2·(i >> 1) + (i & 1).",
        "edge_cases": ["n = 0"],
    },
    {
        "id": "BIT-004", "title": "Missing Number", "difficulty": "Easy",
        "pattern": "Bit Manipulation", "also": ["Hashing"], "data_structure": "Array",
        "prerequisites": ["BIT-001"], "minutes": 10,
        "outcome": "Compare sum formula, set and XOR approaches.",
        "source": "Classic (LeetCode 268)",
        "description": "`nums` contains n distinct numbers from 0..n with exactly one missing. Return the missing number.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 10^4",
        "hints": ["Expected sum n(n+1)/2 minus actual sum.", "Or XOR all indices and values."],
        "function": "missing_number",
        "signature": "def missing_number(nums: list[int]) -> int:",
        "tests": [[[[3, 0, 1]], 2], [[[0, 1]], 2], [[[9, 6, 4, 2, 3, 5, 7, 0, 1]], 8], [[[1]], 0]],
        "approaches": [
            {"name": "Sum formula", "idea": "Gauss sum minus actual.", "time": "O(n)", "space": "O(1)",
             "code": """def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)"""},
            {"name": "XOR", "idea": "XOR of 0..n and all values leaves the missing one.", "time": "O(n)", "space": "O(1)",
             "code": """def missing_number(nums):
    x = len(nums)
    for i, v in enumerate(nums):
        x ^= i ^ v
    return x"""},
        ],
        "comparison": "Both are O(1) space. XOR avoids overflow in fixed-width languages (not an issue in Python).",
        "key_insight": "Known complete set − observed set = missing element.",
        "edge_cases": ["Missing 0", "Missing n"],
    },
    {
        "id": "BIT-005", "title": "Reverse Bits", "difficulty": "Easy",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["BIT-002"], "minutes": 15,
        "outcome": "Build a result by shifting bits in from the other end.",
        "source": "Classic (LeetCode 190)",
        "description": "Reverse the bits of a 32-bit unsigned integer n and return the result.",
        "io": "Input: n (int, 0 <= n < 2^32). Output: int.",
        "constraints": "32-bit unsigned",
        "hints": ["32 times: result = (result << 1) | (n & 1); n >>= 1."],
        "function": "reverse_bits",
        "signature": "def reverse_bits(n: int) -> int:",
        "tests": [[[43261596], 964176192], [[4294967293], 3221225471], [[0], 0]],
        "approaches": [
            {"name": "Bit by bit", "idea": "Shift out of n, shift into result.", "time": "O(32)", "space": "O(1)",
             "code": """def reverse_bits(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result"""},
        ],
        "key_insight": "Fixed-width operations must loop exactly width times (leading zeros matter).",
        "edge_cases": ["Leading zeros"],
    },
    {
        "id": "BIT-006", "title": "Power of Two", "difficulty": "Easy",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["BIT-002"], "minutes": 5,
        "outcome": "A power of two has exactly one set bit: n > 0 and n & (n - 1) == 0.",
        "source": "Classic (LeetCode 231)",
        "description": "Return True if n is a power of two.",
        "io": "Input: n (int). Output: bool.",
        "constraints": "-2^31 <= n <= 2^31 - 1",
        "hints": ["What does n & (n - 1) do to a number with a single set bit?"],
        "function": "is_power_of_two",
        "signature": "def is_power_of_two(n: int) -> bool:",
        "tests": [[[1], True], [[16], True], [[3], False], [[0], False], [[-16], False]],
        "approaches": [
            {"name": "Divide by 2 repeatedly", "idea": "Loop.", "time": "O(log n)", "space": "O(1)"},
            {"name": "Single-bit test", "idea": "n & (n - 1) == 0.", "time": "O(1)", "space": "O(1)",
             "code": """def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0"""},
        ],
        "key_insight": "Bit identities turn loops into O(1) checks.",
        "edge_cases": ["0 and negatives"],
    },
    {
        "id": "BIT-007", "title": "Single Number Among Triples", "difficulty": "Medium",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["BIT-001"], "minutes": 25,
        "outcome": "Count each bit position modulo 3.",
        "source": "Classic (LeetCode 137 - Single Number II)",
        "description": "Every element appears three times except one, which appears once. Return it with O(1) extra space.",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 3·10^4; -2^31 <= nums[i] <= 2^31 - 1",
        "hints": ["For each of 32 bit positions, sum the bits; sum % 3 is the single number's bit.",
                  "Python ints are unbounded: convert the 32-bit result back to signed."],
        "function": "single_number_triples",
        "signature": "def single_number_triples(nums: list[int]) -> int:",
        "tests": [[[[2, 2, 3, 2]], 3], [[[0, 1, 0, 1, 0, 1, 99]], 99], [[[-2, -2, 1, 1, 4, 1, 4, 4, -4, -2]], -4]],
        "approaches": [
            {"name": "Counter", "idea": "O(n) space.", "time": "O(n)", "space": "O(n)"},
            {"name": "Per-bit counting mod 3", "idea": "32 positions.", "time": "O(32n)", "space": "O(1)",
             "code": """def single_number_triples(nums):
    result = 0
    for bit in range(32):
        total = sum((x >> bit) & 1 for x in nums)
        if total % 3:
            result |= 1 << bit
    if result >= 2 ** 31:          # convert from 32-bit two's complement
        result -= 2 ** 32
    return result"""},
        ],
        "comparison": "Generalises: if others appear k times, count bits mod k.",
        "key_insight": "Decompose integers into independent bit columns.",
        "edge_cases": ["Negative answer (two's complement conversion)"],
    },
    {
        "id": "BIT-008", "title": "Two Single Numbers", "difficulty": "Medium",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["BIT-001"], "minutes": 25,
        "outcome": "Split numbers into two groups using any set bit of a ^ b.",
        "source": "Classic (LeetCode 260 - Single Number III)",
        "description": "Exactly two elements appear once; all others appear twice. Return the two (any order).",
        "io": "Input: nums (list[int]). Output: list of two ints.",
        "constraints": "2 <= n <= 3·10^4",
        "hints": ["XOR of all = a ^ b, which is non-zero.",
                  "Pick its lowest set bit (x & -x); it differs between a and b. Partition and XOR each group."],
        "function": "single_number_pair", "compare": "unordered",
        "signature": "def single_number_pair(nums: list[int]) -> list[int]:",
        "tests": [[[[1, 2, 1, 3, 2, 5]], [3, 5]], [[[-1, 0]], [-1, 0]], [[[0, 1]], [1, 0]]],
        "approaches": [
            {"name": "XOR partition", "idea": "Lowest differing bit separates a and b.", "time": "O(n)", "space": "O(1)",
             "code": """def single_number_pair(nums):
    both = 0
    for x in nums:
        both ^= x
    low = both & -both
    a = 0
    for x in nums:
        if x & low:
            a ^= x
    return [a, both ^ a]"""},
        ],
        "key_insight": "A differing bit is a perfect partition key.",
        "edge_cases": ["Negative numbers"],
    },
    {
        "id": "BIT-009", "title": "Sum Without Plus", "difficulty": "Medium",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["BIT-001"], "minutes": 25,
        "outcome": "Simulate addition: XOR = sum without carry, AND<<1 = carry; mask for 32-bit in Python.",
        "source": "Classic (LeetCode 371 - Sum of Two Integers)",
        "description": "Return a + b without using + or -.",
        "io": "Input: a, b (int). Output: int.",
        "constraints": "-1000 <= a, b <= 1000",
        "hints": ["Loop: a, b = a ^ b, (a & b) << 1 until b == 0.",
                  "Python ints never overflow, so mask with 0xFFFFFFFF and convert back to signed."],
        "function": "get_sum",
        "signature": "def get_sum(a: int, b: int) -> int:",
        "tests": [[[1, 2], 3], [[2, 3], 5], [[-1, 1], 0], [[-12, -8], -20]],
        "approaches": [
            {"name": "Masked carry loop", "idea": "Emulate 32-bit arithmetic.", "time": "O(32)", "space": "O(1)",
             "code": """def get_sum(a, b):
    mask = 0xFFFFFFFF
    while b & mask:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    a &= mask
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)"""},
        ],
        "key_insight": "Know your language: Python needs explicit masking for fixed-width tricks.",
        "edge_cases": ["Negative numbers", "Carry propagation"],
    },
    {
        "id": "BIT-010", "title": "Maximum XOR of Two Numbers", "difficulty": "Medium",
        "pattern": "Bit Manipulation", "also": ["Trie", "Greedy"], "data_structure": "Trie / HashSet",
        "prerequisites": ["TRI-001", "BIT-001"], "minutes": 35,
        "outcome": "Greedily decide bits from high to low, checking feasibility with prefixes in a set (or a bit trie).",
        "source": "Classic (LeetCode 421)",
        "description": "Return the maximum value of nums[i] XOR nums[j].",
        "io": "Input: nums (list[int]). Output: int.",
        "constraints": "1 <= n <= 2·10^5; 0 <= nums[i] < 2^31",
        "hints": ["Build the answer bit by bit from the top: can this bit be 1?",
                  "candidate = answer | bit; it's achievable if p ^ candidate is in the prefix set for some prefix p."],
        "function": "find_maximum_xor",
        "signature": "def find_maximum_xor(nums: list[int]) -> int:",
        "tests": [[[[3, 10, 5, 25, 2, 8]], 28], [[[14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]], 127], [[[0]], 0]],
        "approaches": [
            {"name": "All pairs", "idea": "O(n²).", "time": "O(n²)", "space": "O(1)"},
            {"name": "Greedy bits + prefix set", "idea": "a ^ b = c ⟺ a ^ c = b.", "time": "O(31 n)", "space": "O(n)",
             "code": """def find_maximum_xor(nums):
    answer = 0
    for bit in range(30, -1, -1):
        answer <<= 1
        candidate = answer | 1
        prefixes = {x >> bit for x in nums}
        if any(p ^ candidate in prefixes for p in prefixes):
            answer = candidate
    return answer"""},
            {"name": "Binary trie", "idea": "For each number walk the trie choosing opposite bits.", "time": "O(31 n)", "space": "O(31 n)"},
        ],
        "key_insight": "Maximise bitwise values greedily from the most significant bit.",
        "edge_cases": ["Single element"],
    },
    {
        "id": "BIT-011", "title": "Bitwise AND of a Range", "difficulty": "Medium",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["BIT-002"], "minutes": 20,
        "outcome": "The AND of a range is the common binary prefix of its endpoints.",
        "source": "Classic (LeetCode 201)",
        "description": "Return the bitwise AND of all integers in [left, right].",
        "io": "Input: left, right (int). Output: int.",
        "constraints": "0 <= left <= right <= 2^31 - 1",
        "hints": ["Any bit that changes within the range becomes 0.", "Shift both right until equal; shift back."],
        "function": "range_bitwise_and",
        "signature": "def range_bitwise_and(left: int, right: int) -> int:",
        "tests": [[[5, 7], 4], [[0, 0], 0], [[1, 2147483647], 0], [[12, 15], 12]],
        "approaches": [
            {"name": "AND all numbers", "idea": "Up to 2^31 iterations.", "time": "O(right - left)", "space": "O(1)"},
            {"name": "Common prefix", "idea": "Shift until equal.", "time": "O(32)", "space": "O(1)",
             "code": """def range_bitwise_and(left, right):
    shift = 0
    while left != right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift"""},
        ],
        "key_insight": "Counting through a range flips every bit below the common prefix.",
        "edge_cases": ["left == right"],
    },
    {
        "id": "BIT-012", "title": "Hamming Distance", "difficulty": "Easy",
        "pattern": "Bit Manipulation", "data_structure": "Integer",
        "prerequisites": ["BIT-002"], "minutes": 5,
        "outcome": "XOR marks differing bits; count them.",
        "source": "Classic (LeetCode 461)",
        "description": "Return the number of positions at which the bits of x and y differ.",
        "io": "Input: x, y (int). Output: int.",
        "constraints": "0 <= x, y <= 2^31 - 1",
        "hints": ["popcount(x ^ y)."],
        "function": "hamming_distance",
        "signature": "def hamming_distance(x: int, y: int) -> int:",
        "tests": [[[1, 4], 2], [[3, 1], 1], [[0, 0], 0]],
        "approaches": [
            {"name": "XOR + popcount", "idea": "bin(x ^ y).count('1').", "time": "O(32)", "space": "O(1)",
             "code": """def hamming_distance(x, y):
    return bin(x ^ y).count('1')"""},
        ],
        "key_insight": "XOR = 'where do they differ?'.",
        "edge_cases": ["Equal numbers"],
    },
]
