def sieve_optimized_space(N: int):
    """
    Optimized Sieve of Eratosthenes using only odd numbers.
    Each odd number (2k + 1) is mapped to index k = number // 2.

    Overall Time Complexity : O(N log log N)
        - Array initialization: O(N / 2)
        - Sieving odd multiples: 1/2 * O(N log log N) = O(N log log N) (approx 2x faster operations)
        - Collecting primes   : O(N / 2)
        Total Time = O(N log log N)

    Overall Space Complexity: O(N / 2) ≈ O(N)
        - Boolean array size  : (N // 2) + 1 elements -> O(N / 2) auxiliary space (50% memory reduction)
        - Primes result list  : O(π(N)) ≈ O(N / log N)
        Total Space = O(N / 2)
    """
    if N < 2:
        return []                                       # Time: O(1), Space: O(1)

    # Only odd numbers are represented: index k represents 2*k + 1
    size = (N // 2) + 1                                 # Time: O(1), Space: O(1)
    is_prime = [True] * size                            # Time: O(N / 2), Space: O(N / 2) -> cuts array space by ~50%

    primes = [2]                                        # Time: O(1), Space: O(1) -> 2 is the only even prime

    # Iterate over odd numbers only up to √N
    for i in range(3, int(N ** 0.5) + 1, 2):            # Time: runs O(√N / 2) iterations
        if is_prime[i // 2]:                            # Time: O(1) check
            # Mark only odd multiples of i starting from i*i, stepping by 2*i
            # (Because i*i + i is even and already excluded; stepping by 2*i keeps numbers odd)
            # Inner loop executes (N / (2*i)) times for odd prime i.
            # Sum over odd primes: Σ (N / (2*p)) = 1/2 * O(N log log N)
            for j in range(i * i, N + 1, 2 * i):        # Time: O(N / (2*i)), Space: O(1)
                is_prime[j // 2] = False                # Time: O(1) per update

    # Collect primes: linear scan over odd numbers
    for i in range(3, N + 1, 2):                        # Time: O(N / 2) iterations
        if is_prime[i // 2]:                            # Time: O(1) check
            primes.append(i)                            # Time: O(1) amortized, Space: O(π(N)) ≈ O(N / log N)

    return primes                                       # Output Space: O(π(N)) ≈ O(N / log N)


# ---------------------------------------------------
# 🧪 Driver Code
# ---------------------------------------------------

if __name__ == "__main__":
    N = 50
    primes = sieve_optimized_space(N)

    print(f"Prime numbers from 1 to {N}:")
    print(primes)
    print("Total primes:", len(primes))
