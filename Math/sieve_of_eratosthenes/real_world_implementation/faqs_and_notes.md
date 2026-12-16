# Important Notes & Interesting FAQs

[← Back to Overview](./Readme.md)

---

### Q1. Why is `10^9 + 7` (`1000000007`) everywhere in DSA, competitive programming, and rolling hashes?

Three engineering reasons collide in one number:
1. **No 32-bit addition overflow:** $(10^9 + 7) + (10^9 + 7) < 2^{31} - 1$.
2. **No 64-bit multiplication overflow:** $(10^9 + 7)^2 \approx 10^{18} < 2^{63} - 1$.
3. **It is prime:** Every non-zero integer $a < p$ is guaranteed to have a modular multiplicative inverse ($a^{-1} \equiv a^{p-2} \bmod p$ by Fermat's Little Theorem), making modular division possible.

---

### Q2. Will we ever "run out" of 1024-bit primes for RSA?

Not even close. By the **Prime Number Theorem**, prime density near $N$ is $\approx 1 / \ln(N)$. Near $2^{1024}$, roughly **1 in every 710 integers** (1 in 355 odd numbers) is prime—yielding over **$10^{305}$** distinct 1024-bit primes (compared to only ~$10^{80}$ atoms in the observable universe).

---

### Q3. Can two servers ever accidentally pick the same RSA prime?

Not with a healthy CSPRNG—**but it actually happened in production!**

In the famous *"Mining Your Ps and Qs"* (2012) study, researchers downloaded millions of public HTTPS certificates and ran a **fast batch GCD** ($\gcd(n_1, n_2)$) across pairs. Thousands of low-entropy IoT routers had booted with identical RNG seeds, accidentally sharing one prime factor $p$—letting researchers factor their RSA keys in **milliseconds** instead of billions of years.

---

### Q4. Rule of Thumb: Sieve of Eratosthenes vs. Miller–Rabin — when to use which?

- **Use Sieve of Eratosthenes** when you need *all* primes up to $N \le 10^8$, fast prime factorization across many queries (Smallest Prime Factor / SPF array), or a small-prime pre-filter table.
- **Use Miller–Rabin** when testing *individual* massive numbers ($> 10^{12}$, e.g., 1024-bit RSA primes) after a quick sieve pre-filter.

---

### Q5. Why isn't `1` considered a prime number?

If `1` were prime, the **Fundamental Theorem of Arithmetic** (unique prime factorization) would break:
$$12 = 2^2 \cdot 3 = 1 \cdot 2^2 \cdot 3 = 1^5 \cdot 2^2 \cdot 3 \dots$$
This would invalidate Euler's totient formula, RSA correctness proofs, and every prime-factorization algorithm.

---

[← Diffie–Hellman & ECC](./diffie_hellman_ecc.md) | [Overview](./Readme.md)

