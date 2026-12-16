# Hash Table Distribution & Collision Resistance

[← Back to Overview](./Readme.md)

---

## 📌 The Core Problem: Real-World Keys Have Patterns

In textbooks, hash table keys look uniformly random. In real production systems, keys are **heavily structured**:
- **Memory addresses / pointers** are aligned to 4, 8, or 16 bytes (`0x1000, 0x1008, 0x1010, ...`).
- **Database primary keys / timestamps** arrive in multiples of `10`, `60`, or `1000` ms.
- **String hashes** often cluster when characters share common ASCII offsets.

A hash table maps a key $k$ to an array index using modulo arithmetic:
$$\text{index} = h(k) \bmod m$$

> **Bit-Level Intuition:** Taking `x % 16` (a power of 2) literally discards everything except the **last 4 binary bits** of `x`—so any pattern in those low bits (like 8-byte memory alignment ending in `...000`) causes instant collisions. Taking `x % 17` (a prime) forces **every bit** of `x` to contribute to the remainder.

---

## 🧠 Mathematical Intuition: Why $\gcd(\text{stride}, m) = 1$ Matters

Suppose incoming keys increase by a constant stride $s$ (e.g., 8-byte aligned structs: $0, 8, 16, 24, \dots$). The number of distinct buckets visited modulo $m$ is strictly:
$$\text{Distinct Buckets Hit} = \frac{m}{\gcd(s, m)}$$

- **Composite Table Size ($m = 16$, Stride $s = 8$):**
  $\gcd(8, 16) = 8 \implies \frac{16}{8} = \mathbf{2}$ buckets!
  Out of 16 available memory slots, **14 slots sit completely empty forever** while buckets `0` and `8` pile up with massive collision chains. Lookup degrades from $O(1)$ to $O(n)$.

- **Prime Table Size ($m = 17$, Stride $s = 8$):**
  Because $17$ is prime, $\gcd(s, 17) = 1$ for *every* stride not divisible by 17.
  $$\frac{17}{\gcd(8, 17)} = \frac{17}{1} = \mathbf{17\text{ buckets!}}$$
  Every single bucket is utilized evenly, preserving true **$O(1)$ average lookup time**.

```text
100 keys with 8-byte alignment (0, 8, 16, ..., 792):

m = 16 (Composite)                       m = 17 (Prime)
Bucket  0: ████████████████████ (50)     Bucket  0: ███ (6)
Bucket  1: (0)                           Bucket  1: ███ (6)
Bucket  2: (0)                           Bucket  2: ███ (6)
...                                      ...
Bucket  8: ████████████████████ (50)     Bucket 15: ███ (6)
Bucket  9..15: (0)                       Bucket 16: ██  (5)
► Used: 2/16 buckets | Max Chain: 50     ► Used: 17/17 buckets | Max Chain: 6
```

---

## 🔍 Open Addressing & Double Hashing

In open-addressing hash tables using **double hashing**, probe slots follow:
$$h(k, i) = \bigl(h_1(k) + i \cdot h_2(k)\bigr) \bmod m \quad (i = 0, 1, 2, \dots)$$
If $m$ is prime and $1 \le h_2(k) < m$, then $\gcd(h_2(k), m) = 1$ is automatically guaranteed—meaning the probe sequence is mathematically proven to **visit all $m$ slots** without getting trapped in a short infinite loop while empty slots still exist.

---

## 🏗️ Real-World Production Implementations & Trade-offs

- **C++ GCC `libstdc++` (`std::unordered_map`):** Stores a hard-coded lookup table of primes (roughly doubling at each rehash: `2, 5, 11, 23, 47, 97, 193, 389, ...`) precomputed using sieve logic to guarantee distribution regardless of user hash quality.
- **.NET `Dictionary<TKey, TValue>`:** Uses `HashHelpers.primes` and searches for the next prime whenever the table grows beyond its load factor.
- **Rolling String Hashes (Rabin–Karp, Git/rsync/plagiarism engines):** Computes $\sum s_i \cdot B^i \bmod P$ using a prime base $B$ and large prime modulus $P$ (e.g., $10^9 + 7$ or $2^{61} - 1$) to minimize hash collisions on patterned text.
- **Important Systems Trade-off (Why Java `HashMap`, Python `dict`, and Rust `HashMap` use Powers of 2):**
  On modern CPUs, `% m` executes an integer division instruction (`IDIV`, ~15–40 clock cycles), whereas `& (2^k - 1)` is a **1-cycle bitwise AND**. These runtimes safely use power-of-2 table sizes *only* because they pay upfront for high-avalanche **bit-mixing hash functions** (Java's `h ^ (h >>> 16)` perturbation, Python/Rust's **SipHash**, or Abseil's SwissTable + Murmur/wyhash) that scramble high and low bits before masking. Prime sizing remains the classic defense whenever raw or lightweight hashes are used.

---

## 🧩 Implementation: Composite vs. Prime Bucket Distribution & Sieve-Backed Resizer

```python
def next_prime_via_sieve(min_capacity: int) -> int:
    """Find the smallest prime >= min_capacity (Bertrand's postulate guarantees one <= 2*n)."""
    limit = max(3, min_capacity * 2)
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    for candidate in range(max(2, min_capacity), limit + 1):
        if is_prime[candidate]:
            return candidate
    raise RuntimeError("Unreachable by Bertrand's Postulate")


def analyze_hash_distribution(keys: list[int], table_size: int) -> None:
    buckets = [0] * table_size
    for k in keys:
        buckets[k % table_size] += 1
    used = sum(1 for count in buckets if count > 0)
    print(
        f"m = {table_size:2d} | Buckets used: {used:2d}/{table_size:2d} "
        f"| Max chain length: {max(buckets):2d}"
    )


if __name__ == "__main__":
    # Simulate 100 8-byte aligned memory addresses: 0, 8, 16, ..., 792
    aligned_pointers = [i * 8 for i in range(100)]
    analyze_hash_distribution(aligned_pointers, table_size=16)  # 2/16 used, max chain = 50
    analyze_hash_distribution(aligned_pointers, table_size=17)  # 17/17 used, max chain = 6
    print("Next prime capacity after doubling 17:", next_prime_via_sieve(17 * 2))  # 37
```

---

[← RSA Cryptography](./rsa_cryptography.md) | [Overview](./Readme.md) | [Next: PRNG →](./prng.md)

