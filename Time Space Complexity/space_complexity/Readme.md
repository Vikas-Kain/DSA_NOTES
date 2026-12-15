# 💾 Space Complexity

## 📌 What is Space Complexity?

**Space Complexity** is the total memory an algorithm requires to execute as a function of its input size ($n$).

- **Objective:** Minimize memory usage or choose the most memory-efficient algorithm among alternatives.
- **Two Components of Memory:**
  - **Input Space:** Memory required to store the input data (e.g., the array being sorted).
  - **Auxiliary Space:** Extra/temporary memory used during execution (variables, helper data structures, recursion call stack).

> **Crucial Distinction:** Algorithm efficiency usually focuses on **Auxiliary Space**, since it represents the extra overhead your algorithm adds to the system.

### Why Analyze Space?
- **Hardware Constraints:** Embedded systems and mobile devices have limited RAM.
- **Cloud Cost:** On platforms like AWS/Azure, you pay directly for allocated memory.
- **Scalability:** Duplicating a 1,000-item dataset is harmless, but duplicating 1 billion items can crash a server.

---

## 📊 Best, Average, and Worst Case

While less frequently highlighted than in time complexity, memory usage can still depend on the input:

- **Best Case:** Minimum memory used (e.g., finding the answer early and exiting before building a full data structure).
- **Average Case:** Typical memory usage across expected inputs.
- **Worst Case:** Maximum memory used (e.g., a recursion tree reaching its maximum depth).

---

## 📈 Common Space Complexities

### 1. $O(1)$ — Constant Space
Uses a fixed amount of memory regardless of input size.
```text
FUNCTION Swap(a, b):
    temp = a              # Only one extra variable
    a = b
    b = temp
```

### 2. $O(\log n)$ — Logarithmic Space
Almost always comes from the **recursive call stack** when the problem size halves each step.
```text
FUNCTION RecursiveBinarySearch(arr, low, high, target):
    IF low > high: RETURN -1
    mid = low + (high - low) / 2
    IF arr[mid] == target: RETURN mid
    IF arr[mid] > target:
        RETURN RecursiveBinarySearch(arr, low, mid - 1, target)
    ELSE:
        RETURN RecursiveBinarySearch(arr, mid + 1, high, target)
# Each recursive call adds 1 frame; halving n gives log(n) max stack depth.
```

### 3. $O(n)$ — Linear Space
Memory grows directly with input size — either from **allocated structures** or **linear recursion depth**.

**a) Data Structure Allocation:**
```text
FUNCTION SquareList(arr, n):
    new_list = ARRAY OF SIZE n    # Extra space grows with n
    FOR i FROM 0 TO n - 1:
        new_list[i] = arr[i] * arr[i]
    RETURN new_list
```

**b) Recursive Call Stack:**
```text
FUNCTION Countdown(n):
    IF n <= 0: RETURN
    Countdown(n - 1)              # Holds n active stack frames at once
```
> ⚠️ Even without creating an array, recursion consumes **Call Stack** memory — $n$ nested calls take $O(n)$ space.

### 4. $O(n \log n)$ — Linearithmic Space
Rare; occurs when an algorithm has $O(\log n)$ levels/steps and retains $O(n)$ extra data at each level.
- **Example:** Storing every level of a Merge Sort tree (a structure of $O(\log n)$ levels where each level stores $n$ elements).

### 5. $O(n^2)$ — Quadratic Space
Common when allocating 2D matrices or tables based on input size.
```text
FUNCTION CreateMatrix(n):
    matrix = 2D ARRAY OF SIZE [n][n]    # n * n units of space
    RETURN matrix                       # e.g., Graph Adjacency Matrix
```

---

## 🎯 The "In-Place" Goal

In DSA, a common optimization goal is converting $O(n)$ or $O(n \log n)$ space algorithms into **in-place algorithms**.

- An **in-place** algorithm transforms the input using only **$O(1)$** (or **$O(\log n)$** stack) auxiliary space by reusing the existing memory instead of allocating copies.

---

## 🧮 Rules for Analyzing Space Complexity

1. **Count Primitive Variables:** Simple variables (`int`, `float`, `bool`) take $O(1)$ space.
2. **Check Collections:** Arrays, lists, hash maps, or sets of size $n$ take $O(n)$ space *(exclude input containers for auxiliary space)*.
3. **Spot Dynamic Growth:** Allocations like `new Array(n)` or `append()` inside loops increase space complexity.
4. **Include the Call Stack:** A recursion depth of $d$ requires $O(d)$ stack space.
5. **Drop Constants & Lower-Order Terms:** Keep only the dominant term (e.g., two size-$n$ arrays: $O(2n) \rightarrow O(n)$).

### Worked Example
```text
FUNCTION MixedFunction(n):
    SET temp_val = 10             # Primitive variable: O(1)
    SET results = EMPTY LIST      # Dynamic list

    FOR i FROM 0 TO n - 1:
        APPEND (i * 2) TO results # Grows to n elements: O(n)

    RETURN results
```

- **Breakdown:** `temp_val` $= O(1)$, `results` $= O(n)$
- **Total Auxiliary Space:** $O(1) + O(n) \implies$ **$O(n)$**

---

## ⚖️ Time vs. Space Trade-off

In engineering, you rarely get something for nothing: you can often make an algorithm **faster by using more memory**, or **save memory by doing more computation**.

| Technique / Algorithm | Time | Auxiliary Space | Trade-off Direction |
| :--- | :---: | :---: | :--- |
| **Bubble Sort** | $O(n^2)$ | $O(1)$ | **Saves Space** — slow, but in-place. |
| **Merge Sort** | $O(n \log n)$ | $O(n)$ | **Saves Time** — fast, needs extra merge buffers. |
| **Fibonacci (Memoized)** | $O(n)$ *(from $O(2^n)$)* | $O(n)$ | **Space $\rightarrow$ Time** — caches subproblem results in an array/hash map. |
| **Data Compression (`.zip`, Streaming)** | Higher CPU | Lower Disk / Bandwidth | **Time $\rightarrow$ Space** — spends CPU time packing/unpacking to shrink size. |
| **StringBuilder / Dynamic Array** | $O(1)$ amortized *(from $O(n^2)$)* | Extra buffer capacity | **Space $\rightarrow$ Time** — pre-allocates memory to avoid repeated copying. |

---

## 🌍 Real-World Trivia & Case Studies

- **NASA's Voyager 1 Spacecraft (68 KB RAM):** Located over 14 billion miles away with less memory than a single low-resolution photo. During its 2023 software fix, engineers couldn't "add more RAM"—they performed extreme **auxiliary space analysis**, stripping code down to bare primitives so memory never overflowed the 45-year-old hardware.
- **GTA Online's Space-for-Time Fix:** Switching a 63,000-item JSON duplicate check from an $O(n^2)$ nested scan to an $O(n)$-space Hash Map slashed 6-minute load times by **70%**.

---

## ❓ Study FAQs & Common Traps

### 1. Recursion Space: Total Calls vs. Max Stack Depth?
Recursion space depends on the **maximum call stack depth**, **not** the total number of calls—finished frames are popped and reused.
- *Classic Interview Trap:* Naive recursive Fibonacci makes $O(2^n)$ function calls, yet uses only **$O(n)$ space** because the call tree is at most $n$ levels deep at any moment.

### 2. Does the output array count toward Auxiliary Space?
By standard DSA/interview convention, **no**—auxiliary space counts only *extra temporary memory* beyond the input and the required output. *(Always clarify this assumption aloud in interviews.)*

### 3. Does Tail Recursion reduce space to $O(1)$?
Only if the language/compiler implements **Tail Call Optimization (TCO)** (e.g., C/C++ with `-O2`, functional languages). **Python and Java do not perform TCO**, so tail recursion still takes $O(n)$ stack space there.

### 4. Watch out for "Hidden" Memory Allocations
Even without `new Array()`, certain operations silently allocate $O(n)$ memory:
- **String/List Slicing** in recursion (e.g., `arr[1:]` in Python copies the subarray on every call, turning $O(n)$ space into $O(n^2)$).
- **Pass-by-Value** of large containers instead of passing by reference/index.
- **Immutable String Concatenation** inside loops (allocates a new string every iteration).


