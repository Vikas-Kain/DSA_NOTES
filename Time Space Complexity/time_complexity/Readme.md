# ⏱️ Time Complexity

## 📌 What is Time Complexity?

**Time Complexity** is a theoretical measure of how an algorithm's runtime grows as a function of its input size ($n$).

- It is **not** measured in seconds (which vary by hardware); it measures the **rate of growth**.
- **Core question:** *"If the input size doubles, does the runtime stay the same, double, or quadruple?"*
- **Objective:** Minimize runtime or choose the fastest algorithm among alternatives.

### Why Analyze Time Complexity?
- **Predictability:** Know if code will hang or crash before deploying at scale.
- **Comparison:** Objective yardstick to compare different approaches.
- **Scalability:** Identify an algorithm's breaking point as data grows.

---

## 📊 Best, Average, and Worst Case Analysis

Runtime depends on both **input size** and **input arrangement** (lucky, typical, or worst). Using a **phonebook search** of $n$ names:

| Case | Notation | Bound | Question Answered | Phonebook Analogy | Purpose / Notes |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Best** | $\Omega$ (Big-Omega) | Lower bound *(never faster)* | *"How lucky can we get?"* | 1st name on 1st page | Theoretical peak efficiency; rarely relied on in practice. |
| **Average** | $\Theta$ (Big-Theta) | Tight bound *(exact growth rate)* | *"What happens usually?"* | ~Middle of book ($n/2$) | Typical real-world behavior; hardest to compute; vital for algorithms like QuickSort. |
| **Worst** | $O$ (Big-O) | Upper bound *(never slower)* | *"What is the absolute limit?"* | Last name or not found | **Industry standard** — guarantees SLAs and prevents hangs/crashes. |

> **Why all three matter — Insertion Sort example:**
> - **Best Case:** $O(n)$ when the list is already sorted.
> - **Worst Case:** $O(n^2)$ when the list is reverse sorted.

---

## 📈 Common Time Complexities (Big-O)

### 1. $O(1)$ — Constant Time
Execution time stays fixed regardless of input size.
```text
FUNCTION GetElement(arr, index):
    RETURN arr[index]
```

### 2. $O(\log n)$ — Logarithmic Time
Input size is divided in half at every step.
```text
FUNCTION BinarySearch(arr, target):
    low = 0, high = length(arr) - 1
    WHILE low <= high:
        mid = low + (high - low) / 2      # Halves search space each iteration
        IF arr[mid] == target:   RETURN mid
        ELSE IF arr[mid] < target: low = mid + 1
        ELSE:                      high = mid - 1
    RETURN -1
```

### 3. $O(n)$ — Linear Time
Runtime grows directly proportional to input size (e.g., a single loop over $n$ elements).
```text
FUNCTION SumArray(arr, n):
    total = 0
    FOR i FROM 0 TO n - 1:
        total = total + arr[i]
    RETURN total
```

### 4. $O(n \log n)$ — Linearithmic Time
Combines linear and logarithmic growth; typical of efficient sorting algorithms.
- **Examples:** MergeSort, QuickSort (average case).

### 5. $O(n^2)$ — Quadratic Time
Common with two nested loops; doubling input size quadruples runtime.
```text
# Naive duplicate check
FOR i FROM 0 TO n - 1:
    FOR j FROM i + 1 TO n - 1:
        IF arr[i] == arr[j]:
            RETURN TRUE
```

### 6. $O(2^n)$ — Exponential Time
Runtime doubles with every $+1$ increase in input size; common in unoptimized recursion.
```text
FUNCTION Fib(n):
    IF n <= 1: RETURN n
    RETURN Fib(n - 1) + Fib(n - 2)
```

### 7. $O(n!)$ — Factorial Time
Grows factorially with $n$; one of the slowest standard complexities.
- **Example:** Brute-force Travelling Salesman Problem (TSP).

---

## 🏆 Ranking: Fastest to Slowest

$$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(2^n) < O(n!)$$

| Complexity | Name | Growth Pattern | Typical Example |
| :---: | :--- | :--- | :--- |
| $O(1)$ | Constant | Fixed | Array index access |
| $O(\log n)$ | Logarithmic | Halves input each step | Binary Search |
| $O(n)$ | Linear | Single pass | Array sum / linear search |
| $O(n \log n)$ | Linearithmic | Divide & conquer sort | MergeSort, QuickSort |
| $O(n^2)$ | Quadratic | Nested loops | Naive duplicate check |
| $O(2^n)$ | Exponential | Doubles per extra input | Recursive Fibonacci |
| $O(n!)$ | Factorial | All permutations | Travelling Salesman (brute force) |

---

## 🧮 Rules for Calculating Big-O

Follow three steps to derive the Big-O complexity of any algorithm:

1. **Identify Operations:** Locate individual statements, loops, and their growth pattern (constant, linear, logarithmic, nested).
2. **Express in Terms of $n$:** Count operations for each part and sum them.
3. **Simplify (Drop Constants & Non-Dominant Terms):** Ignore coefficients, constants, and lower-order terms; keep only the **highest-order term**.
   - $O(3n^2 + 4) \rightarrow O(n^2)$
   - $O(2n^2 + 3n + 5) \rightarrow O(n^2)$ *(for $n = 10^6$, $n^2 = 10^{12}$ makes lower terms negligible)*

### Worked Example
```text
FUNCTION ExampleFunc(n):
    SET a = 5 + 2                   # Constant: 1 op

    FOR i FROM 0 TO n - 1:          # Linear loop: n ops
        PRINT i

    FOR i FROM 0 TO n - 1:          # Nested loop: n * n = n^2 ops
        FOR j FROM 0 TO n - 1:
            PRINT i, j
```

- **Step 1 & 2 (Sum):** $1 + n + n^2 \implies O(n^2 + n + 1)$
- **Step 3 (Keep dominant term):** **$O(n^2)$**

---

## ⏳ Why Big-O Instead of Seconds?

In 1999, NASA's **Mars Climate Orbiter** was lost due to a unit mismatch (metric vs. imperial). Similarly, measuring algorithms in *"seconds"* is meaningless across different CPUs, languages, and workloads.

- On tiny inputs (e.g., $n = 5$), an $O(n^2)$ algorithm can actually run faster than an $O(n)$ algorithm due to smaller overhead.
- As $n$ grows, asymptotic growth dominates completely.

**The "Wait" Scale** *(assuming 1 ms per operation)*:

| Input Size ($n$) | $O(n)$ | $O(n^2)$ |
| :---: | :---: | :---: |
| $100$ | $100\text{ ms}$ | $10\text{ seconds}$ |
| $100{,}000$ | $1.6\text{ minutes}$ | **$317\text{ years}$** |

---

## 🌍 Real-World Trivia & Case Studies

- **GTA Online's $O(n^2)$ Loading Disaster:** For 7 years, GTA Online had ~6-minute load times. In 2021, a developer discovered it ran an $O(n^2)$ duplicate check over a 10 MB JSON file with 63,000 items (~3.9 billion operations). Replacing it with a Hash Map ($O(n)$) cut load times by **70%**, and Rockstar officially patched it.
- **The Power of $O(\log n)$:** In a sorted list of all **8 billion people** on Earth, Binary Search finds any name in at most **33 steps** ($\lceil \log_2(8 \times 10^9) \rceil$), whereas Linear Search averages **4 billion steps**. This is why databases rely on balanced tree indexes like **B-Trees**.
- **"Schlemiel the Painter" (String Concatenation Bug):** Calling `strcat` inside a loop walks from the start of the string on every append ($O(n)$ each time $\implies O(n^2)$ total). Modern languages solve this with `StringBuilder` / dynamic arrays, pre-allocating extra buffer space to achieve **$O(1)$ amortized** appends.

---

## ❓ Study FAQs & Interview Tips

### 1. Competitive Programming Rule of Thumb ($\approx 10^8$ ops/sec)
Use input constraints to guess the target complexity before coding:

| Max $n$ | Acceptable Time Complexity |
| :--- | :--- |
| $n \le 10$ | $O(n!)$ |
| $n \le 20$ | $O(2^n)$ |
| $n \le 500$ | $O(n^3)$ |
| $n \le 10^3 - 10^4$ | $O(n^2)$ |
| $n \le 10^5 - 10^6$ | $O(n \log n)$ |
| $n \le 10^7 - 10^8$ | $O(n)$ |
| $n \ge 10^9$ | $O(\log n)$ or $O(1)$ |

### 2. Why do we omit the base in $O(\log n)$?
By the change-of-base formula, $\log_a n = \frac{\log_b n}{\log_b a}$. Since $\frac{1}{\log_b a}$ is a constant factor and Big-O drops constants, $O(\log_2 n) = O(\log_{10} n) = O(\log n)$.

### 3. What is Amortized Time Complexity?
The **average cost per operation over a worst-case sequence** of operations. For example, appending to a dynamic array (`list` / `vector`) takes $O(n)$ only when it doubles capacity, so $n$ appends take $O(n)$ total time $\implies$ **$O(1)$ amortized** per append.

### 4. What if an algorithm has two independent inputs ($a$ and $b$)?
Keep distinct variables separate—never collapse them into $n$:
- Sequential loops over `a` then `b` $\implies O(a + b)$
- Nested loop of `a` inside `b` $\implies O(a \times b)$

### 5. Is a smaller Big-O always faster in practice?
Not for small inputs. Lower constant factors and CPU cache locality matter—for example, **Insertion Sort** ($O(n^2)$) beats MergeSort ($O(n \log n)$) on tiny arrays, which is why hybrid sorts like **Timsort** and **Introsort** switch to Insertion Sort on small subarrays.


