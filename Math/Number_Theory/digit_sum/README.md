# Finding Digital Root (Repeated Digit Sum)

## 📌 Problem Statement

Given a non-negative integer `n`, repeatedly add all its digits until the result has only a single digit. This single-digit value is called the **Digital Root** (or repeated digit sum).

### Example
For `n = 572`:
1. `5 + 7 + 2 = 14`
2. `1 + 4 = 5` (single digit reached)

**Result:** `5`

---

## ❌ Naive Approach: Repetitively Adding Digits

### 💡 Idea
Computes the digital root by repeatedly summing the digits in a loop until a single-digit value is obtained.
1. Add all the digits of the given number.
2. If the result is a single digit (`< 10`), return it.
3. Otherwise, repeat the same process on the new sum until a single-digit result is reached.

### 🧩 Pseudocode / Implementation
```python
def digital_root_naive(n: int) -> int:
    while n >= 10:
        digit_sum = 0
        while n > 0:
            digit_sum += n % 10
            n //= 10
        n = digit_sum
    return n
```

### ⏱️ Time & Space Complexity
- **Time Complexity:** `O(d)`, where `d` is the total number of digits processed across iterations (or `O(log n)`).
- **Auxiliary Space:** `O(1)`, as only scalar variables are used.
- ❌ **Drawback:** Requires multiple passes and loop iterations, which is suboptimal when handling many queries or large numbers.

---

## 💡 Key Insight: Congruence Modulo 9

Instead of repeatedly summing digits, we can compute the digital root directly in **`O(1)` time** using a mathematical property of numbers in base 10.

### 🧠 Mathematical Intuition & Proof
Any positive integer `n` can be expanded in base 10 as:
$$n = d_k \cdot 10^k + d_{k-1} \cdot 10^{k-1} + \dots + d_1 \cdot 10^1 + d_0 \cdot 10^0$$

Since:
$$10 \equiv 1 \pmod 9 \implies 10^m \equiv 1^m \equiv 1 \pmod 9 \quad (\text{for all } m \ge 0)$$

Taking modulo 9 on both sides:
$$n \equiv d_k(1) + d_{k-1}(1) + \dots + d_1(1) + d_0(1) \pmod 9$$
$$n \equiv \sum_{i=0}^k d_i \pmod 9$$

### 🔍 Crucial Properties
1. **Preserved Remainder:** A number and the sum of its digits always leave the same remainder when divided by `9`.
   - *Example:* For `572`:
     - $572 \pmod 9 = 5$
     - $5 + 7 + 2 = 14 \implies 14 \pmod 9 = 5$
     - $1 + 4 = 5 \implies 5 \pmod 9 = 5$
2. **Invariance:** Repeatedly summing the digits (finding the digital root) does not change this remainder modulo 9.
3. **The Multiples of 9 Exception:**
   - For any non-zero multiple of 9 (e.g., 9, 18, 27, 99):
     - `n % 9 == 0`, but the digital root is `9` (since the sum of digits of a positive number can never be `0`).
4. **Zero Edge Case:**
   - If `n == 0`, its digital root is `0`, which is handled separately.

---

## ✅ Optimal Approach: Mathematical Property (O(1))

### 🧪 Algorithm Steps
1. If `n == 0`, return `0`.
2. If `n % 9 == 0`, return `9`.
3. Otherwise, return `n % 9`.

*(Equivalently represented in a single concise formula: `1 + (n - 1) % 9` for `n > 0`)*

### 🧩 Implementation
```python
def digitalRoot(n: int) -> int:
    # If given number is zero, its digit sum will also be zero
    if n == 0:
        return 0

    # If result of modulo operation is zero, the digit sum is 9
    if n % 9 == 0:
        return 9

    # Otherwise, digital root is simply n % 9
    return n % 9
```

---

## ⏱️ Time & Space Complexity

**Time Complexity: O(1)**
- Consists only of direct arithmetic operations and modulo checks.
- Constant time execution regardless of the size or number of digits of `n`.

**Space Complexity: O(1)**
- Uses `O(1)` auxiliary space as no additional memory or data structures are allocated.

---

## 🚀 Why This Algorithm Is Important
- **Instant O(1) Evaluation:** Avoids digit extraction loops completely.
- **Applications:**
  - **Checksums & Error Detection:** "Casting out nines" used to verify manual arithmetic and data integrity.
  - **Divisibility Tests:** Rapid validation for divisibility by 3 and 9.
  - **Competitive Programming:** Ideal for high-frequency queries or large number theory problems.

---

## 📚 Key Takeaways
- Simulating digit summation takes $O(d)$ or $O(\log n)$ time; modulo arithmetic reduces it to $O(1)$.
- Because $10 \equiv 1 \pmod 9$, the digital root corresponds to $n \pmod 9$.
- Special cases: `0` yields `0`, while non-zero multiples of `9` yield `9`.

---

## 📖 References
- Digital Root (Wikipedia / Wolfram MathWorld)
- Modular Arithmetic & Number Theory Basics
