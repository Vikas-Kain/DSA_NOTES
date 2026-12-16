# Pseudorandom Number Generation (PRNG)

[← Back to Overview](./Readme.md)

---

## 📌 The Core Problem: Deterministic Chaos Without Short Loops

Computers are strictly deterministic machines, yet game engines (procedural world seeds in *Minecraft* or roguelikes, particle physics, loot drops), Monte Carlo financial risk simulations, and fuzz testers need millions of fast, statistically uniform, reproducible random numbers.

A **Pseudorandom Number Generator (PRNG)** maintains an internal integer state $X_n$ and advances it through a finite modular space. Because the state space is finite, **every PRNG eventually repeats**. The engineering goal is to maximize the **period** (cycle length before repetition) and eliminate predictable patterns.

---

## 🧠 Mathematical Role of Primes in PRNGs

1. **Linear Congruential Generator (LCG):**
   $$X_{n+1} = (a \cdot X_n + c) \bmod m$$
   - When $c \neq 0$, the **Hull–Dobell Theorem** proves that an LCG achieves its full period $m$ if and only if:
     1. $\gcd(c, m) = 1$,
     2. $a - 1$ is divisible by **all prime factors** of $m$,
     3. If $4 \mid m$, then $4 \mid (a - 1)$.

2. **Lehmer / Multiplicative LCG (Park–Miller `MINSTD`):**
   Setting $c = 0$ gives $X_{n+1} = (a \cdot X_n) \bmod m$.
   - If $m$ is a **prime number**—specifically the **Mersenne prime** $m = 2^{31} - 1 = 2,147,483,647$—and $a$ is chosen as a **primitive root modulo $m$** (such as $a = 48271$ in C++11 `std::minstd_rand`), the powers $a^1, a^2, \dots, a^{m-1} \bmod m$ are mathematically guaranteed to visit **every single non-zero integer from $1$ to $2,147,483,646$** before repeating!
   - If $m$ were composite (e.g., $m = 100$) or $a$ weren't a primitive root, the generator could collapse into tiny repeating sub-cycles (length 5 or 20) or hit `0` and stay frozen forever.

3. **Mersenne Twister (`MT19937`):**
   Powering Python's standard `random` module, C++ `<random>`, and MATLAB, **MT19937** gets its very name from the **Mersenne Prime** $2^{19937} - 1$ ($\approx 4.3 \times 10^{6001}$).
   - Why a prime exponent? Its state transition is a linear recurrence over the binary field $\mathbb{F}_2$. Choosing a Mersenne prime period ensures the recurrence's characteristic polynomial is **primitive**, fusing the entire state space into **one single astronomical cycle** rather than splintering into short sub-cycles depending on the seed.

---

## ⚠️ Critical Engineering Caveat: PRNG $\neq$ CSPRNG

Standard prime-based PRNGs (LCG, `MT19937`, Xorshift) optimize for **speed and statistical uniformity, NOT security**:
- Observing just **2–3 consecutive outputs** of an LCG—or **624 outputs** of Python's `random` (`MT19937`)—allows an attacker to algebraically reconstruct the internal state and predict every future "random" number.
- **Rule of Thumb:**
  - Use PRNGs (`random`, `std::mt19937`, PCG) for **games, simulations, A/B testing, and Monte Carlo models**.
  - Use OS **CSPRNGs** (`secrets` / `os.urandom` in Python, `crypto.randomBytes` in Node.js, ChaCha20-based DRBGs) for **passwords, OTPs, session tokens, and RSA key generation**.

---

## 🧩 Implementation: Degenerate Composite LCG vs. Prime-Modulus Park–Miller `MINSTD`

```python
class LehmerPRNG:
    """Multiplicative LCG: X_{n+1} = (a * X_n) mod m."""
    def __init__(self, seed: int, a: int, m: int):
        self.state = seed
        self.a = a
        self.m = m

    def next(self) -> int:
        self.state = (self.a * self.state) % self.m
        return self.state


def measure_cycle_length(prng: LehmerPRNG, max_steps: int = 10000) -> int:
    seen = {}
    for step in range(max_steps):
        val = prng.next()
        if val in seen:
            return step - seen[val]
        seen[val] = step
    return max_steps  # Exceeded sample cap


if __name__ == "__main__":
    # 1. Poor composite modulus (m = 100): collapses into a tiny 5-element loop!
    bad_rng = LehmerPRNG(seed=7, a=21, m=100)
    bad_seq = [bad_rng.next() for _ in range(10)]
    print("Bad Composite LCG (m=100, a=21):", bad_seq)
    print("Cycle length:", measure_cycle_length(LehmerPRNG(seed=7, a=21, m=100)))

    # 2. Park-Miller MINSTD (C++ std::minstd_rand): Mersenne prime m = 2^31 - 1, primitive root a = 48271
    MERSENNE_PRIME = 2**31 - 1  # 2,147,483,647
    good_rng = LehmerPRNG(seed=7, a=48271, m=MERSENNE_PRIME)
    good_seq = [good_rng.next() for _ in range(5)]
    print("Park-Miller MINSTD (m=2^31-1): ", good_seq)
    print("Guaranteed full period:        ", MERSENNE_PRIME - 1)
```

---

[← Hash Tables](./hash_tables.md) | [Overview](./Readme.md) | [Next: Distributed Scheduling →](./distributed_scheduling.md)

