# Greatest Common Divisor (GCD) — Euclidean Algorithm

## 📌 Euclidean Theorem

The **Greatest Common Divisor** $\gcd(a, b)$ is the largest positive integer that divides both $a$ and $b$.

**Theorem:** For any integers $a, b$ with $a \neq 0$:

$$\gcd(a, b) = \gcd(b \bmod a,\; a)$$

**Base Case:**
$$\gcd(0, b) = |b|$$

> **Subtraction form:** $\gcd(a, b) = \gcd(a, b - a)$. The modulo form $\gcd(b \bmod a, a)$ performs all $\lfloor b / a \rfloor$ repeated subtractions in a single step.

### Quick Trace: `gcd(18, 48)`
1. `gcd(18, 48)` → `gcd(48 % 18, 18)` = `gcd(12, 18)`
2. `gcd(12, 18)` → `gcd(18 % 12, 12)` = `gcd(6, 12)`
3. `gcd(6, 12)` → `gcd(12 % 6, 6)` = `gcd(0, 6)`
4. Base case reached → **`6`**

### Implementation
```python
def iterative_gcd(a: int, b: int) -> int:
    while a != 0:
        a, b = b % a, a
    return abs(b)

def recursive_gcd(a: int, b: int) -> int:
    if a == 0:
        return abs(b)
    return recursive_gcd(b % a, a)
```

---

## 🧠 Why Does It Work? (Proof of Correctness)

By the Division Algorithm, for $a > 0$, we can write:

$$b = q \cdot a + r, \quad \text{where } r = b \bmod a \text{ and } 0 \le r < a$$

**Claim:** The set of common divisors of $(a, b)$ is identical to the set of common divisors of $(a, r)$.

1. **$d \mid a$ and $d \mid b \implies d \mid r$:**  
   Since $r = b - q \cdot a$, any divisor $d$ of both $a$ and $b$ also divides their linear combination $b - qa = r$.
2. **$d \mid a$ and $d \mid r \implies d \mid b$:**  
   Since $b = q \cdot a + r$, any divisor $d$ of both $a$ and $r$ also divides $qa + r = b$.

Because $(a, b)$ and $(r, a)$ share the **exact same set of common divisors**, their *greatest* common divisor must be equal:

$$\gcd(a, b) = \gcd(r, a) = \gcd(b \bmod a,\; a)$$

**Termination:** Since $0 \le r < a$, the first argument strictly decreases on every step and must eventually reach $0$, at which point $\gcd(0, b) = |b|$.

---

## ⏱️ Time & Space Complexity (with Derivation)

### Time Complexity: $O(\log(\min(a, b)))$

#### Derivation 1 — Halving Every 2 Steps (Intuitive)
**Lemma:** If $0 < a \le b$, then $b \bmod a < \frac{b}{2}$.
- **Case 1 ($a \le \frac{b}{2}$):** Since $b \bmod a < a$, we immediately get $b \bmod a < \frac{b}{2}$.
- **Case 2 ($a > \frac{b}{2}$):** Then $\lfloor b / a \rfloor = 1$, so $b \bmod a = b - a < b - \frac{b}{2} = \frac{b}{2}$.

Now trace 2 steps starting from $(a, b)$ with $0 < a \le b$:
- **Step 1:** $(a, b) \to (r_1, a)$, where $r_1 = b \bmod a < \frac{b}{2}$.
- **Step 2:** $(r_1, a) \to (r_2, r_1)$, where $r_2 = a \bmod r_1 < \frac{a}{2}$.

Both arguments drop by **at least half every 2 steps**. After at most $2 \log_2(\min(a, b))$ steps (plus at most 1–2 initial steps if $a > b$), the first argument reaches $0$.

$$T(a, b) = O(\log(\min(a, b)))$$

#### Derivation 2 — Worst Case via Fibonacci Numbers (Lamé's Theorem)
The algorithm takes the **maximum** number of steps when the remainder shrinks as slowly as possible—i.e., when quotient $q = 1$ at every step. Working backward from $(0, 1)$:

$$(0, 1) \leftarrow (1, 1) \leftarrow (1, 2) \leftarrow (2, 3) \leftarrow (3, 5) \leftarrow \dots \leftarrow (F_k, F_{k+1})$$

**Consecutive Fibonacci numbers** are the worst-case input! Since $F_k \approx \frac{\phi^k}{\sqrt{5}}$ where $\phi = \frac{1 + \sqrt{5}}{2} \approx 1.618$:

$$\min(a, b) \ge F_k \implies k \le \log_\phi(\sqrt{5} \cdot \min(a, b)) = O(\log(\min(a, b)))$$

> **Lamé's Theorem:** The number of division steps never exceeds $5 \times$ the number of base-10 digits of $\min(a, b)$.

---

### Space Complexity

| Implementation | Auxiliary Space | Why |
| :--- | :--- | :--- |
| **Iterative** | $O(1)$ | Only uses two scalar variables updated in-place. |
| **Recursive** | $O(\log(\min(a, b)))$ | Each recursive step adds a frame to the call stack (depth = number of steps). |

> **⚠️ Important Note on Tail Call Optimization (TCO):**  
> Even though `recursive_gcd` is tail-recursive, **Python does NOT perform TCO**, so it still uses $O(\log(\min(a, b)))$ stack space in Python. In compiled languages like C/C++ (with `-O2`), the compiler optimizes it into a loop using $O(1)$ space.

---

## 📝 Important Notes & Properties

1. **Relationship with LCM:**
   $$\text{lcm}(a, b) = \frac{|a \cdot b|}{\gcd(a, b)}$$
   In fixed-width integer languages (C++, Java), compute `(a / gcd(a, b)) * b` instead of `(a * b) / gcd(a, b)` to prevent integer overflow.

2. **Edge Cases:**
   - $\gcd(0, x) = |x|$ (every non-zero integer divides $0$).
   - $\gcd(0, 0) = 0$ by standard programming convention (`math.gcd(0, 0) == 0`, `std::gcd(0, 0) == 0`).
   - **Negative numbers:** $\gcd(a, b) = \gcd(|a|, |b|)$. Always return a non-negative value (`abs(b)`), especially because `%` behaves differently on negative numbers across languages (Python vs C++/Java).

3. **GCD of an Array ($n$ elements, max value $M$):**
   - GCD is associative and commutative: $\gcd(a, b, c) = \gcd(\gcd(a, b), c)$.
   - **Time Complexity is $O(n + \log M)$** (not $O(n \log M)$!).
   - *Why?* If the running GCD drops from $g_{i-1}$ to $g_i$, `gcd(g_{i-1}, arr[i])` takes $1 + O(\log(g_{i-1} / g_i))$ steps. Summing over all $n$ elements telescopes to $n + O(\log(g_0 / g_n)) = O(n + \log M)$.

4. **Coprime Numbers:**  
   $a$ and $b$ are **coprime** (relatively prime) iff $\gcd(a, b) = 1$.

5. **Extended Euclidean Algorithm (Next Step):**  
   Extends Euclid's algorithm to find integers $x, y$ satisfying **Bézout's Identity**:
   $$ax + by = \gcd(a, b)$$
   Used for computing **modular multiplicative inverses** and solving linear Diophantine equations.

6. **Standard Library Built-ins:**
   - **Python:** `math.gcd(a, b)` (supports multiple arguments since Python 3.9, implemented in C).
   - **C++17:** `std::gcd(a, b)` in `<numeric>`.

---

## ❓ FAQs

**Q1. Do we need to swap `a` and `b` if `a > b` before calling `gcd(a, b)`?**  
No. If $a > b$, then $b \bmod a = b$, so `(b % a, a)` automatically becomes `(b, a)` on the first step. Swapping beforehand is completely optional and saves at most 1 iteration.

**Q2. Why use modulo (`b % a`) instead of subtraction (`b - a`)?**  
The subtraction version ($\gcd(a, b) = \gcd(a, b - a)$) is mathematically valid but takes $O(\max(a, b))$ time in the worst case (e.g., $\gcd(1, 10^9)$ takes $10^9$ steps). Modulo compresses all repeated subtractions into one operation, reducing time to $O(\log(\min(a, b)))$.

**Q3. Why is the time complexity $O(\log(\min(a, b)))$ instead of $O(\log(\max(a, b)))$?**  
After the first step (or second, if $a > b$), the larger number is replaced by a remainder strictly smaller than $\min(a, b)$. From that point onward, both numbers are $\le \min(a, b)$, so the total number of steps depends only on $\min(a, b)$.

**Q4. Can `recursive_gcd` hit Python's recursion limit (`RecursionError`)?**  
For standard 64-bit integers ($\le 2^{63} - 1 \approx 9.2 \times 10^{18}$), the worst-case Fibonacci depth is only ~92 calls—well below Python's default limit of `1000`. However, for huge arbitrary-precision integers (thousands of digits), prefer `iterative_gcd` or `math.gcd`.

**Q5. Is there anything faster than the Euclidean Algorithm?**  
**Binary GCD (Stein's Algorithm)** avoids division/modulo by using bit-shifts and subtraction ($\gcd(2u, 2v) = 2\gcd(u, v)$, etc.). It has the same $O(\log(\min(a, b)))$ step complexity, but can be faster in hardware/low-level code or for very large multi-precision integers where division is costly.

