# Strings

## Introduction

### What is a String?
A **String** is a fundamental data structure representing a sequence of characters. While humans read them as words or sentences, computers store them as a contiguous block of data in memory (similar to arrays).

### Key Characteristics
- **Sequential Access:** Each character occupies a specific position (index), typically **0-based** in modern languages.
- **Variable Length:** Ranges from an empty string (`""`, length `0`) to millions of characters, limited only by available memory.
- **Character Diversity:** Supports more than just letters:
  - **Alphanumerics:** `a-z`, `A-Z`, `0-9`
  - **Symbols & Whitespace:** `!`, `@`, `#`, space (`' '`), `\t` (tab), `\n` (newline)
  - **Unicode:** Emojis (`😊`) and non-Latin scripts (`Ω`, `中`)

### Memory Storage Paradigms
Programming languages primarily store strings in RAM using one of two models:

1. **Null-Terminated Model (Low-Level — e.g., C)**
   - Represents a string as a plain character array terminated by a special **Null Terminator (`\0`)**.
   - **Risk:** If `\0` is accidentally overwritten, the program continues reading adjacent memory, leading to crashes or security vulnerabilities (**buffer overflows**).

2. **Length-Prefixed Model (Modern — e.g., Java, Python, C++)**
   - Stores the string's length as separate integer metadata alongside the characters.
   - **Advantage:** The runtime knows the exact number of bytes to read upfront without scanning for a terminator.

---

## Character Encoding (ASCII & Unicode)

Computers only store numbers, so every character maps to a numeric code point:

| Encoding | Size per Character | Coverage & Key Notes |
| :--- | :--- | :--- |
| **ASCII** | 1 byte (7-bit, `0–127`) | English letters, digits, basic punctuation. Key codes to remember: `'0'` = `48`, `'A'` = `65`, `'a'` = `97`. |
| **UTF-8** | 1–4 bytes (variable) | Backward-compatible with ASCII; standard on the web and in Go/Rust/Python I/O. |
| **UTF-16** | 2 or 4 bytes | Internal format in Java, JavaScript, and C#. Characters outside the Basic Multilingual Plane (like most emojis) use **surrogate pairs** (2 code units = 4 bytes). |

> **DSA Tip:** Because ASCII letters are contiguous, `'c' - 'a'` maps `'a'–'z'` to indices `0–25`, letting you use a fixed `int[26]` frequency array ($O(1)$ space) instead of a HashMap.

---

## Language-Specific Implementations of Strings

How a language manages strings in memory directly determines the performance of string algorithms.

### Mutability vs. Immutability
This is the **most critical distinction in DSA string problems** — whether a string's content can be modified after initialization.

#### Immutable Strings *(Java, Python, C#, JavaScript)*
- **Fixed State:** Once created, the string's content and memory allocation are locked and cannot be altered directly.
- **Copy-on-Modify:** Any modification (like concatenation) allocates a new string in memory, copies the original characters, and appends the new data.
- **Cleanup Overhead:** Discarded intermediate strings are left for the **Garbage Collector (GC)** to clean up.
- **Performance Impact:** Repeated concatenation in a loop (e.g., `str = str + "a"` 1,000 times) creates 999 throwaway strings, causing severe memory churn and lag.

#### Mutable Strings *(C++, Java `StringBuilder` / `StringBuffer`)*
- **Flexible Structure:** Characters can be modified directly in place at the existing memory buffer without creating a new object on each edit.
- **Efficiency:** Produces no throwaway objects and imposes zero Garbage Collector overhead, making heavy text manipulation significantly faster.

### Comparison

| Feature | Immutable Strings (Java, Python, C#, JS) | Mutable Strings (C++, Java `StringBuilder`) |
| :--- | :--- | :--- |
| **Behavior** | Content cannot change once created. | Content can be modified in place. |
| **Modification** | Changing one character creates a brand-new string. | Changes occur at the existing memory address. |
| **Pros** | Thread-safe; easier to cache and intern. | Highly efficient for heavy editing. |
| **Cons** | High overhead for frequent updates. | Requires manual memory management (in some languages). |

---

## Memory Optimization: String Interning

To avoid storing duplicate text in memory, many runtimes maintain a **String Constant Pool** (also called **String Interning**).

- **How it works:** When identical string literals are created (e.g., `s1 = "Apple"` and `s2 = "Apple"`), the runtime stores `"Apple"` **once** in the pool and points both `s1` and `s2` to the same memory address.
- **Why immutability enables it:** Sharing one memory address is only safe because neither reference can mutate the characters underneath the other.
- **Bonus — Small String Optimization (SSO):** In C++, `std::string` typically stores short strings (usually $\le 15$–$22$ bytes) directly inside the object on the stack, skipping heap allocation altogether.

---

## The Performance Trap: "Schlemiel the Painter"

In the classic programming fable, *Schlemiel the Painter* paints a line down a road while leaving his paint bucket at the very start—walking further and further back every time he dips his brush.

### The Concatenation Problem
Appending to an **immutable string inside a loop** suffers from the exact same quadratic trap ($O(n^2)$). Each iteration does **not** just append one character—it:
1. Allocates a new, larger memory block.
2. Copies **every existing character** from start to end into the new string.
3. Appends the new character and discards the old string.

Over $n$ iterations, total character copies grow as:

$$1 + 2 + 3 + \dots + n = \frac{n(n+1)}{2} = O(n^2)$$

```java
// Trap: creates a new string and copies all prior characters on every iteration -> O(n^2)
String myString = "";
for (char c : veryLongData.toCharArray()) {
    myString = myString + c;
}
```

### The Solution: Mutable Buffers (String Builders)
Use a **mutable buffer** that pre-allocates extra capacity ("breathing room") and doubles in size only when full, giving **amortized $O(1)$** per append and **$O(n)$** overall:

- **Java:** `StringBuilder` (`sb.append(c);` then `sb.toString()`)
- **Python:** Collect into a list and join once (`"".join(chars)`)
- **C++:** `std::string::push_back(c)` or `+=` (mutates in place)

```java
// Efficient: amortized O(1) append -> O(n) total
StringBuilder sb = new StringBuilder();
for (char c : veryLongData.toCharArray()) {
    sb.append(c);
}
String myString = sb.toString();
```

---

## Key Terminology, Complexities & DSA Patterns

### Substring vs. Subsequence vs. Prefix / Suffix
A frequent source of bugs in DSA problems is confusing contiguous and non-contiguous slices. For `s = "abc"` (length $n = 3$):

| Term | Contiguous? | Order Preserved? | Examples from `"abc"` | Count (for length $n$) |
| :--- | :---: | :---: | :--- | :--- |
| **Substring** | Yes | Yes | `""`, `"a"`, `"ab"`, `"bc"`, `"abc"` | $\frac{n(n+1)}{2} + 1$ |
| **Subsequence** | No | Yes | `""`, `"a"`, `"ac"`, `"abc"` | $2^n$ |
| **Prefix** | Yes (from index `0`) | Yes | `""`, `"a"`, `"ab"`, `"abc"` | $n + 1$ |
| **Suffix** | Yes (to index `n-1`) | Yes | `""`, `"c"`, `"bc"`, `"abc"` | $n + 1$ |

### Common Operation Complexities

| Operation | Immutable (`Java` / `Python`) | Mutable (`C++ std::string` / `StringBuilder`) | Notes |
| :--- | :---: | :---: | :--- |
| **Index Access (`s[i]`)** | $O(1)$ | $O(1)$ | Direct offset in contiguous memory. |
| **Length (`s.length()`)** | $O(1)$ | $O(1)$ | $O(n)$ for C-style `strlen()` (scans for `\0`). |
| **Append 1 char** | $O(n)$ | Amortized $O(1)$ | Immutable copies the entire string. |
| **Substring / Slice (len $k$)** | $O(k)$ | $O(k)$ | Allocates and copies $k$ characters. |
| **Equality Check** | $O(\min(n, m))$ | $O(\min(n, m))$ | $O(1)$ fast-fail when lengths differ. |
| **Pattern Search (len $m$ in $n$)** | $O(n \cdot m)$ | $O(n \cdot m)$ | Naive worst-case; $O(n + m)$ with KMP, Z-Algorithm, or Rabin-Karp (avg). |

### Core DSA String Patterns (Quick Map)

| Problem Type | Go-To Technique | Classic Examples |
| :--- | :--- | :--- |
| **Palindromes / Reversals** | Two Pointers | Valid Palindrome, Reverse Words |
| **Longest/Shortest Substring with Constraint** | Sliding Window + Frequency Array/Map | Longest Substring Without Repeating Characters, Minimum Window Substring |
| **Anagrams / Character Counts** | Frequency Array (`int[26]`) or HashMap | Group Anagrams, Valid Anagram |
| **Exact Pattern Matching** | KMP, Z-Algorithm, or Rolling Hash (Rabin-Karp) | `strStr()`, Repeated Substring Pattern |
| **Prefix Lookups / Dictionaries** | Trie (Prefix Tree) | Autocomplete, Word Search II |

---

## Frequently Asked Questions (FAQs)

### 1. Why is `String` immutable in languages like Java and Python?
Immutability provides three core benefits:
- **Security:** Strings hold sensitive values like file paths, URLs, and DB credentials—immutability prevents them from being altered mid-operation.
- **Caching:** Enables **String Interning** (sharing one memory object across identical literals) and safe hash-code caching for HashMaps.
- **Thread Safety:** Multiple threads can read the same string concurrently without synchronization or data corruption.

### 2. When should I use `+` vs. `StringBuilder` (or `join()`)?
- Use **`+`** for simple, one-off expressions (e.g., `"Hello " + name`) — compilers often optimize these automatically.
- Use **`StringBuilder`** (Java/C#) or **`"".join(list)`** (Python) whenever building or modifying strings **inside a loop** to avoid the $O(n^2)$ *Schlemiel the Painter* trap.

### 3. What is the difference between `==` and `.equals()` for Strings?
This is a **Reference vs. Value** distinction (Java):
- **`==`** compares **memory addresses** (whether both variables point to the exact same object).
- **`.equals()`** compares **character content** (whether the two strings contain the same sequence of characters).
- *Tip:* Always use `.equals()` for text comparison in Java. *(Note: In Python, `==` compares value while `is` compares memory identity.)*

### 4. How do Emojis and Special Characters affect String length?
Not every character fits in 1 byte:
- **ASCII** (`A-Z`, `0-9`) takes **1 byte**.
- **Unicode (UTF-8 / UTF-16):** Emojis (like `🚀`) and many non-Latin scripts require **2–4 bytes** (stored as **surrogate pairs** in UTF-16).
- *Interview Trap:* In Java/JavaScript, `"🚀".length()` returns **`2`**, not `1`, because `.length()` counts UTF-16 code units rather than human-perceived characters.

### 5. What is "String Interning"?
A memory optimization where the runtime maintains a pool of unique string literals. When a literal is created, the runtime reuses the existing pooled reference if present instead of allocating duplicate memory.

### 6. How do you check if a string is a Palindrome efficiently?
Use the **Two-Pointer Technique**:
1. Start pointers at `left = 0` and `right = n - 1`.
2. Compare `s[left]` and `s[right]`; if they differ, return `false` immediately.
3. Move inward (`left++`, `right--`) until they meet.
- **Complexity:** $O(n)$ time, $O(1)$ extra space.

### 7. What is the "Null Terminator" and why does it matter?
In low-level languages like C, strings are raw character arrays without stored length metadata. The `\0` character acts as a stop marker; omitting or overwriting it causes the program to read past the array boundary, triggering **buffer overflows**, crashes, or security vulnerabilities.


