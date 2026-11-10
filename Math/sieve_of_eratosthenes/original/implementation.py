def sieve_of_eratosthenes(N: int):
    """
    Returns a list of all prime numbers from 1 to N using
    the Sieve of Eratosthenes algorithm.

    Overall Time Complexity : O(N log log N)
        - Step 1 (Array allocation & init) : O(N)
        - Step 2 (Sieving/Marking multiples): O(N log log N) (Harmonic series sum over primes)
        - Step 3 (Collecting primes)       : O(N)
        Total Time = O(N) + O(N log log N) + O(N) = O(N log log N)

    Overall Space Complexity: O(N)
        - primes boolean array             : O(N) auxiliary space
        - result list (primes found)       : O(π(N)) ≈ O(N / log N) space
        Total Space = O(N)
    """
    if N < 2:
        return []                                       # Time: O(1), Space: O(1)

    # Step 1: Initialize prime array of size N + 1
    primes = [True] * (N + 1)                           # Time: O(N), Space: O(N) -> allocates boolean array
    primes[0] = primes[1] = False                       # Time: O(1), Space: O(1) -> 0 and 1 are not prime

    # Step 2: Mark non-prime numbers
    # Outer loop runs for numbers up to √N
    for i in range(2, int(N ** 0.5) + 1):               # Time: O(√N) iterations
        if primes[i]:                                   # Time: O(1) check
            # Start marking multiples from i*i because any smaller multiple
            # k*i (where k < i) has already been marked by factor k.
            # Inner loop executes (N / i) times for prime i.
            # Sum over all primes p <= √N: Σ (N / p) = N * Σ (1/p) = O(N log log N)
            for j in range(i * i, N + 1, i):            # Time: O(N / i), Space: O(1)
                primes[j] = False                       # Time: O(1) per assignment

    # Step 3: Collect prime numbers
    result = []                                         # Space: O(1) initially
    for i in range(2, N + 1):                           # Time: O(N) -> linear scan through range [2, N]
        if primes[i]:                                   # Time: O(1) check
            result.append(i)                            # Time: O(1) amortized, Space: O(π(N)) ≈ O(N / log N)

    return result                                       # Output Space: O(π(N)) ≈ O(N / log N)


# ---------------------------------------------------
# 🧪 Driver Code
# ---------------------------------------------------

if __name__ == "__main__":
    N = 50

    primes = sieve_of_eratosthenes(N)

    print(f"Prime numbers from 1 to {N}:")
    print(primes)

    print("\nTotal primes found:", len(primes))
