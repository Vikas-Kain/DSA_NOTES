def build_spf(N: int):
    """
    Builds Smallest Prime Factor (SPF) array for numbers up to N using Sieve.

    Overall Time Complexity : O(N log log N) (One-time precomputation)
        - Array initialization: O(N)
        - Sieve SPF marking   : O(N log log N) (Harmonic series sum over primes)
        Total Time = O(N) + O(N log log N) = O(N log log N)

    Overall Space Complexity: O(N)
        - spf array of size N + 1: O(N) auxiliary space
        Total Space = O(N)
    """
    spf = list(range(N + 1))                            # Time: O(N), Space: O(N) -> spf[i] = i initially

    # Sieve up to √N
    for i in range(2, int(N ** 0.5) + 1):               # Time: runs O(√N) iterations
        if spf[i] == i:                                 # Time: O(1) check -> if True, i is prime
            # Mark smallest prime factor for multiples of i starting at i*i
            # Inner loop executes (N / i) times for prime i.
            # Total work across primes: Σ (N / p) = O(N log log N)
            for j in range(i * i, N + 1, i):            # Time: O(N / i), Space: O(1)
                if spf[j] == j:                         # Time: O(1) -> only update if not already marked by a smaller prime
                    spf[j] = i                          # Time: O(1) -> i is the smallest prime factor of j

    return spf                                          # Space: O(N) array returned


def prime_factorization(n: int, spf):
    """
    Returns prime factorization of n using precomputed SPF in O(log n) time per query.

    Overall Time Complexity : O(log n) per query
        - Since smallest prime factor >= 2, n is divided by at least 2 at each step.
        - Loop runs at most log2(n) times (number of prime factors).
        - Each lookup and hash map update is O(1).
        Total Time = O(log n)

    Overall Space Complexity: O(log n) (or O(k) where k is distinct prime factors)
        - factors dictionary stores distinct prime factors and their counts (k <= log2(n)).
        Total Space = O(log n)
    """
    factors = {}                                        # Space: O(1) initially, grows to O(k) distinct factors

    while n > 1:                                        # Time: runs O(log n) iterations (at most log2(n) prime factors)
        prime = spf[n]                                  # Time: O(1), Space: O(1) -> instant O(1) SPF lookup
        factors[prime] = factors.get(prime, 0) + 1      # Time: O(1) average hash map lookup & update
        n //= prime                                     # Time: O(1), Space: O(1) -> reduces n by dividing by prime

    return factors                                      # Space: O(k) where k <= log2(n)


# ---------------------------------------------------
# 🧪 Driver Code
# ---------------------------------------------------

if __name__ == "__main__":
    MAX_N = 10**6

    # Precompute SPF: Time O(MAX_N log log MAX_N), Space O(MAX_N)
    spf = build_spf(MAX_N)

    numbers = [60, 84, 97, 1000000]

    # Each query runs in O(log num) Time and O(log num) Space
    for num in numbers:
        print(f"Prime factorization of {num}:")
        print(prime_factorization(num, spf))
        print()
