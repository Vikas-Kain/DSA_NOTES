# Modern Key Exchange: Diffie–Hellman & Elliptic Curve Cryptography (TLS 1.3, WhatsApp, Signal)

[← Back to Overview](./Readme.md)

---

If RSA was the hero of the 1990s–2010s internet, **Diffie–Hellman (DH)** and **Elliptic Curve Cryptography (ECC)** run almost all modern encrypted traffic today—in fact, **TLS 1.3 completely removed RSA key exchange** in favor of **ECDHE**!

---

## 📌 Why It Matters Even More Than RSA Today

- **Perfect Forward Secrecy (PFS):**
  With classic RSA key exchange, if a hacker records your encrypted banking traffic today and steals the bank's private key 5 years later, they can decrypt *all* past traffic. **Ephemeral Diffie–Hellman (DHE / ECDHE)** generates throwaway session keys over a public **prime field $\mathbb{F}_p$** for every single connection—compromising the bank's server key later still cannot decrypt past sessions.
- **12x Smaller & Faster Keys (ECC):**
  Elliptic curves defined modulo a huge prime—most famously **Curve25519**, which uses the prime $p = 2^{255} - 19$—deliver the same security at **256 bits** that RSA needs **3,072 bits** to achieve. That's why WhatsApp, Signal, SSH (`ed25519`), WireGuard VPN, and HTTPS/TLS 1.3 rely on prime-field ECC.

---

## 🧠 How Prime-Modulus Diffie–Hellman Works (The Paint-Mixing Intuition)

Riya and the Bank agree openly on a large prime $p$ and a generator $g$ (like agreeing on a shared public base color of paint):

1. **Riya** picks a secret integer $a$ and broadcasts $A = g^a \bmod p$.
2. **Bank** picks a secret integer $b$ and broadcasts $B = g^b \bmod p$.
3. **Shared Secret Computation:**
   - Riya computes: $S = B^a \bmod p = (g^b)^a \bmod p = g^{ab} \bmod p$
   - Bank computes: $S = A^b \bmod p = (g^a)^b \bmod p = g^{ab} \bmod p$

Both arrive at the **exact same secret key $S$** without ever sending it over the network!

```text
Public Parameters: prime p = 23, generator g = 5

[ Riya ]                                              [ Bank ]
  Secret: a = 6                                         Secret: b = 15
  A = 5^6 mod 23 = 8                                    B = 5^15 mod 23 = 19
         │                                                      │
         ├─────────────────── sends A = 8 ─────────────────────►│
         │◄────────────────── sends B = 19 ─────────────────────┤
         │              (Hacker sees p=23, g=5, A=8, B=19)      │
         ▼                                                      ▼
  S = 19^6 mod 23 = 2                                   S = 8^15 mod 23 = 2
```

- **The Hacker's Trap (Discrete Logarithm Problem):**
  Knowing $p, g, g^a \bmod p$, and $g^b \bmod p$, recovering $a$ or $b$ is just as computationally infeasible as factoring RSA's $n$—and **only works reliably when $p$ is a carefully chosen safe prime** ($p = 2q + 1$, where $q$ is also prime). If $p - 1$ has only small prime factors, the **Pohlig–Hellman algorithm** breaks the key quickly.

---

## 🧩 Implementation: Diffie–Hellman Key Exchange in Python

```python
import secrets


def diffie_hellman_demo(p: int = 23, g: int = 5) -> None:
    """Toy Diffie-Hellman exchange (in production, p is >= 2048 bits or replaced by Curve25519)."""
    # Ephemeral private secrets generated using CSPRNG
    riya_secret = secrets.randbelow(p - 2) + 1
    bank_secret = secrets.randbelow(p - 2) + 1

    # Public values sent over the open internet
    A = pow(g, riya_secret, p)
    B = pow(g, bank_secret, p)

    # Both independently derive the identical shared secret
    riya_shared = pow(B, riya_secret, p)
    bank_shared = pow(A, bank_secret, p)

    assert riya_shared == bank_shared
    print(f"Public (p={p}, g={g}) -> Riya sends A={A}, Bank sends B={B}")
    print(f"Derived Shared Secret: {riya_shared} (match={riya_shared == bank_shared})")


if __name__ == "__main__":
    diffie_hellman_demo()
```

---

[← Distributed Scheduling](./distributed_scheduling.md) | [Overview](./Readme.md) | [Next: Important Notes & FAQs →](./faqs_and_notes.md)

