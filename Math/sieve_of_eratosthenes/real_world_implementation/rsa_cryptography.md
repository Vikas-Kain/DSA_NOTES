# The "Digital Bodyguards" of Online Banking: Asymmetric Cryptography (RSA & TLS)

[← Back to Overview](./Readme.md)

---

## 📌 The Core Problem: Secure Communication Over Untrusted Networks

Imagine **Riya** wants to log into her banking app or transfer funds to **Arjun**. The moment she taps **Submit**, her data leaves her phone and hops across dozens of untrusted intermediaries—public Wi-Fi routers, ISP switches, undersea cables, and third-party gateways. Any attacker performing packet sniffing or a Man-in-the-Middle (MITM) attack along that route can read raw network packets.

Why not just encrypt the data with a shared secret password (symmetric encryption)?
- **The Key Distribution Problem:** For Riya's phone and the bank's server to share a secret key, they would first have to send that key across the very same untrusted public internet—where the hacker would immediately steal it.

**Asymmetric Cryptography (Public-Key Cryptography)** solves this paradox using a mathematically linked key pair:
- A **Public Key** `(n, e)` broadcast openly to the world — used **only to lock (encrypt)** data.
- A **Private Key** `(n, d)` kept strictly inside the bank's Hardware Security Module (HSM) — used **only to unlock (decrypt)** data.

> **Easy Analogy (The Open Padlock):** Imagine the bank mails thousands of unlocked padlocks (Public Keys) to anyone who asks, while keeping the single physical key (Private Key) inside its vault. Riya puts her password in a box and snaps the bank's padlock shut—even *she* can no longer reopen it, and neither can a hacker. Only the bank's vault key can unlock it.

```text
                       Public Key Broadcast: (n = 3233, e = 17)
                ◄───────────────────────────────────────────────────────┐
                                                                        │
[ Riya's Device ]                                              [ Bank's Private Server ]
  Plaintext: m = 65                                              Secret Primes: p = 61, q = 53
  Encrypts:  c = 65^17 mod 3233 = 2790                           Totient:       φ(n) = 3120
        │                                                        Private Key:   d = 2753
        │  Ciphertext: "2790"                                           ▲
        ▼                                                               │
[ Public Internet / Hacker ]                                            │
  Intercepts: c = 2790, n = 3233, e = 17                                │
  Needs d  ──► Needs φ(n) = (p-1)(q-1) ──► Must factor n = p * q        │
  (Computationally infeasible for 2048-bit / 617-digit n!)              │
        │                                                               │
        └──────────────────( Ciphertext "2790" arrives )────────────────┘
                                Decrypts: 2790^2753 mod 3233 = 65
```

---

## 🧠 The Mathematical Solution: The Trapdoor One-Way Function

The **RSA algorithm** (Rivest–Shamir–Adleman) relies on a **trapdoor one-way function**: an operation that is trivially fast in one direction, practically impossible to reverse without secret knowledge, yet effortlessly reversible if you possess the "trapdoor" (the original prime factors $p$ and $q$).

Let's walk through the **complete RSA mathematics** using the small concrete primes $p = 61$ and $q = 53$:

1. **Choose Two Secret Primes:**
   $$p = 61, \quad q = 53$$

2. **Compute the Public Modulus $n$:**
   $$n = p \times q = 61 \times 53 = 3233$$

3. **Compute Euler's Totient $\phi(n)$ (kept secret):**
   The count of integers in $[1, n]$ coprime to $n$ is:
   $$\phi(n) = (p - 1)(q - 1) = 60 \times 52 = 3120$$
   > **Key Insight:** Knowing $n$ alone does **not** give you $\phi(n)$. Computing $\phi(n)$ from $n$ is mathematically equivalent to factoring $n$ back into $p$ and $q$.

4. **Choose a Public Exponent $e$:**
   Pick $e$ such that $1 < e < \phi(n)$ and $\gcd(e, \phi(n)) = 1$.
   - Here, let $e = 17$ (since $\gcd(17, 3120) = 1$).
   - *(In production systems, almost everyone uses the Fermat prime $e = 65537 = 2^{16} + 1$ because its binary form `10000000000000001` has only two `1` bits, making modular exponentiation extremely fast.)*

5. **Compute the Private Exponent $d$ (kept secret):**
   Find the modular multiplicative inverse of $e$ modulo $\phi(n)$ using the **Extended Euclidean Algorithm**:
   $$e \cdot d \equiv 1 \pmod{\phi(n)}$$
   $$17 \cdot d \equiv 1 \pmod{3120} \implies d = 2753$$
   *(Check: $17 \times 2753 = 46801 = 15 \times 3120 + 1$.)*

6. **Encryption (Riya's Phone):**
   To send a message represented as integer $m = 65$ (ASCII `'A'`), Riya computes using fast modular exponentiation:
   $$c = m^e \bmod n = 65^{17} \bmod 3233 = 2790$$

7. **Decryption (Bank's Server):**
   The bank raises the ciphertext to its secret exponent $d$:
   $$m = c^d \bmod n = 2790^{2753} \bmod 3233 = 65$$
   This always recovers $m$ because of **Euler's Theorem**: since $e \cdot d = k \cdot \phi(n) + 1$,
   $$c^d \equiv (m^e)^d = m^{k \cdot \phi(n) + 1} = (m^{\phi(n)})^k \cdot m \equiv 1^k \cdot m = m \pmod n$$

---

## ⏱️ Why the Hacker Is Trapped: The Computational Asymmetry

For $n = 3233$, a laptop factors it in microseconds. In production online banking, **RSA-2048** or **RSA-3072** is used: each prime $p, q$ is **1024 to 1536 bits** (~309 to 463 decimal digits), producing a modulus $n$ of **617 to 925 decimal digits**.

| Operation | Algorithm | Time Complexity ($k$-bit modulus $n$) | Real-World Time (RSA-2048) |
| :--- | :--- | :--- | :--- |
| **Multiply $p \times q$** | Karatsuba / Schönhage–Strassen | $O(k^{1.585})$ to $O(k \log k)$ | **< 0.01 milliseconds** |
| **Encrypt / Decrypt** | Binary Modular Exponentiation (+ CRT) | $O(k^3)$ (or faster with Karatsuba) | **~0.1 – 2 milliseconds** |
| **Attack: Trial Division** | Divide up to $\sqrt{n}$ | $O(\sqrt{n}) = O(2^{k/2})$ | **$10^{290}+$ years** (heat death of universe) |
| **Attack: Best Classical** | General Number Field Sieve (GNFS) | $\exp\!\left(O\!\left(k^{1/3} (\log k)^{2/3}\right)\right)$ | **Millions–billions of years** on current supercomputers |
| **Attack: Quantum (Future)** | Shor's Algorithm | $O(k^3)$ quantum gates | Threatens RSA once large fault-tolerant quantum computers exist (motivating Post-Quantum Cryptography like ML-KEM) |

---

## 🔗 Where the Sieve of Eratosthenes Fits in Production Key Generation

A common misconception is that RSA libraries run the Sieve of Eratosthenes up to $2^{1024}$ to find $p$ and $q$. That is physically impossible—the array would need more bits than atoms in the observable universe.

Instead, production cryptography libraries (**OpenSSL**, **BoringSSL**, **Go `crypto/rsa`**) use a **Two-Stage Hybrid Pipeline** where the **Sieve of Eratosthenes is the critical Stage-1 performance accelerator**:

1. **Precompute Small Primes (Sieve of Eratosthenes):** At startup, generate all small primes up to a bound (e.g., primes $\le 1000$ or $\le 65,536$).
2. **Stage 1 — Sieve / Small-Prime Filtering:** Generate a random 1024-bit odd candidate $X$. Immediately test divisibility against the sieved small primes (or use an incremental sieve window over $[X, X + W]$).
   - Just checking divisibility against the **168 primes $\le 1000$** eliminates **91.9% of all random integers** (and **83.8% of random odd integers**) in nanoseconds!
3. **Stage 2 — Miller–Rabin Primality Test:** Only the ~8%–16% of candidates that survive the sieve pass to the expensive probabilistic **Miller–Rabin test** (e.g., 40–64 rounds, giving a false-positive error probability $< 4^{-40} \approx 10^{-24}$).

Without Stage-1 sieve filtering, RSA key generation on mobile devices and TLS servers would be **6x to 10x slower**.

---

## 🏦 Production Reality: How Real Online Banking Uses RSA (TLS/HTTPS)

Textbook RSA alone is **never** deployed directly on passwords or HTTP bodies in production. Real banking platforms (TLS 1.2 / TLS 1.3) add four crucial engineering layers:

1. **Hybrid Encryption (Asymmetric + Symmetric):**
   RSA is ~1,000x slower than symmetric ciphers and can only encrypt messages smaller than $n$ (256 bytes for RSA-2048). In HTTPS:
   - **Asymmetric crypto (RSA / ECDHE)** runs *once* during the TLS handshake to authenticate the bank's X.509 digital certificate and safely negotiate a temporary symmetric session key.
   - **Symmetric crypto (AES-256-GCM or ChaCha20-Poly1305)** encrypts Riya's actual password, cookies, and fund transfer payload at gigabytes per second.
2. **Randomized Padding (RSA-OAEP):**
   Textbook RSA is deterministic—encrypting `"Password123"` twice produces identical ciphertexts, allowing attackers to test guesses against the public key. Production RSA wraps every message in **OAEP (Optimal Asymmetric Encryption Padding)**, injecting fresh random bytes so the same plaintext produces a completely different ciphertext every time.
3. **Chinese Remainder Theorem (CRT) & Side-Channel Defense:**
   Servers store $d_p = d \bmod (p-1)$ and $d_q = d \bmod (q-1)$ to decrypt ~4x faster via CRT, and use **blinding + constant-time arithmetic** so attackers cannot infer private key bits by measuring millisecond variations in server response times.
4. **Prime Spacing Guardrail ($|p - q|$ Must Be Large):**
   If $p$ and $q$ are chosen too close to each other, **Fermat's Factorization** ($n = a^2 - b^2 = (a-b)(a+b)$ starting near $\sqrt{n}$) breaks even a 2048-bit key in milliseconds. Production key generators explicitly reject pairs where $|p - q|$ is too small.

---

## 🧩 Implementation: Textbook RSA + Sieve-Accelerated Prime Generation

```python
import random


def sieve_small_primes(limit: int) -> list[int]:
    """Generate small primes via Sieve of Eratosthenes for Stage-1 candidate filtering."""
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    return [i for i, flag in enumerate(is_prime) if flag]


SMALL_PRIMES = sieve_small_primes(1000)


def is_probable_prime(n: int, rounds: int = 20) -> bool:
    """Two-stage primality check: Sieve small-prime filter + Miller-Rabin test."""
    if n < 2:
        return False

    # Stage 1: Fast Sieve-based small-prime trial division (eliminates ~91.9% of composites)
    for p in SMALL_PRIMES:
        if n == p:
            return True
        if n % p == 0:
            return False

    # Stage 2: Miller-Rabin probabilistic primality test
    # Write n - 1 = 2^r * d with d odd
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(rounds):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False  # Definitely composite
    return True


def generate_large_prime(bits: int) -> int:
    """Generate a random prime of the requested bit-length (demo; use `secrets` in prod)."""
    while True:
        # Force top bit (ensures exact bit length) and bottom bit (ensures odd)
        candidate = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(candidate):
            return candidate


def rsa_demo_small():
    """Walkthrough with p=61, q=53 (mirrors the banking example)."""
    p, q = 61, 53
    n = p * q                     # 3233
    phi = (p - 1) * (q - 1)       # 3120
    e = 17                        # Public exponent: gcd(17, 3120) == 1
    d = pow(e, -1, phi)           # Private exponent: 2753

    message = 65                  # Plaintext integer (e.g., ASCII 'A')
    ciphertext = pow(message, e, n)
    decrypted = pow(ciphertext, d, n)

    print(f"Public Key  (n, e): ({n}, {e})")
    print(f"Private Key (n, d): ({n}, {d})")
    print(f"Encrypted: {message} -> {ciphertext}")
    print(f"Decrypted: {ciphertext} -> {decrypted}")


if __name__ == "__main__":
    rsa_demo_small()
    p_big = generate_large_prime(256)
    print(f"Sample 256-bit prime ({len(str(p_big))} digits): {p_big}")
```

---

[← Overview](./Readme.md) | [Next: Hash Tables →](./hash_tables.md)

