import math


def simple_sieve(limit: int):
    """
    Standard Sieve of Eratosthenes to generate base primes up to limit = floor(sqrt(high)).

    Overall Time Complexity : O(limit * log log limit)
        - Array initialization: O(limit)
        - Sieving loop        : O(limit * log log limit)
        Total Time = O(limit * log log limit)

    Overall Space Complexity: O(limit)
        - mark boolean array  : O(limit)
        - primes list         : O(π(limit)) ≈ O(limit / log limit)
        Total Space = O(limit)
    """
    primes = []                                         # Space: O(1) initially, holds primes up to limit
    mark = [True] * (limit + 1)                         # Time: O(limit), Space: O(limit) boolean array
    for p in range(2, limit + 1):                       # Time: O(limit) loop
        if mark[p]:                                     # Time: O(1) check
            primes.append(p)                            # Time: O(1) amortized, Space: O(π(limit))
            # Mark multiples of prime p starting from p*p
            for i in range(p * p, limit + 1, p):        # Time: O(limit / p), Space: O(1)
                mark[i] = False                         # Time: O(1) per update
    return primes                                       # Space: O(limit / log limit) primes returned


def segmented_sieve(low: int, high: int):
    """
    Segmented Sieve of Eratosthenes.
    Finds all prime numbers in the range [low, high].
    Let M = high - low + 1 (the segment range size).

    Overall Time Complexity : O((sqrt(high) + M) * log log sqrt(high))
        - Step 1 (Simple sieve up to sqrt(high)): O(sqrt(high) * log log sqrt(high))
        - Step 2 (Allocate segment array)     : O(M)
        - Step 3 (Mark multiples in segment)  : O(M * log log sqrt(high)) (sum of M / p over primes p <= sqrt(high))
        - Step 4 (Collect primes)             : O(M)
        Total Time = O((sqrt(high) + M) * log log sqrt(high))

    Overall Space Complexity: O(sqrt(high) + M)
        - Base primes & mark array (Step 1)   : O(sqrt(high))
        - Segment boolean array (Step 2)      : O(M)
        - Result list (Step 4)                : O(π(low, high))
        Total Space = O(sqrt(high) + M) (far less memory than standard sieve's O(high))
    """
    if low < 2:
        low = 2                                         # Time: O(1), Space: O(1)
    
    if low > high:
        return []                                       # Time: O(1), Space: O(1)

    # Step 1: Find all primes up to sqrt(high) using simple sieve
    limit = int(math.sqrt(high))                        # Time: O(1), Space: O(1)
    primes = simple_sieve(limit)                        # Time: O(√high * log log √high), Space: O(√high)

    # Step 2: Create a boolean array for the range [low, high]
    # is_prime[i] represents the number (low + i)
    range_size = high - low + 1                         # Time: O(1), Space: O(1) -> segment size M
    is_prime = [True] * range_size                      # Time: O(M), Space: O(M) boolean array for segment

    # Step 3: Use base primes to mark multiples in [low, high]
    # Sum over base primes: Σ (M / p) = M * Σ (1/p) = O(M * log log √high)
    for p in primes:                                    # Time: runs O(π(√high)) ≈ O(√high / log √high) times
        # Find the smallest multiple of p in range [low, high] that is >= low
        start = (low // p) * p                          # Time: O(1), Space: O(1)
        if start < low:                                 # Time: O(1)
            start += p                                  # Time: O(1)
        
        # If start is p itself, advance to next multiple (p is prime, not composite)
        if start == p:                                  # Time: O(1)
            start += p                                  # Time: O(1)
            
        # Mark multiples of p inside the segment as False
        for j in range(start, high + 1, p):             # Time: O(M / p), Space: O(1)
            is_prime[j - low] = False                   # Time: O(1) per update

    # Step 4: Collect all primes in the range
    result = []                                         # Space: O(1) initially
    for i in range(range_size):                         # Time: O(M) -> linear scan of segment of size M
        if is_prime[i]:                                 # Time: O(1) check
            result.append(low + i)                      # Time: O(1) amortized, Space: O(π(low, high))
            
    return result                                       # Output Space: O(π(low, high))


# ---------------------------------------------------
# 🧪 Driver Code
# ---------------------------------------------------

if __name__ == "__main__":
    # Example: Find primes between 10 and 50
    low = 10
    high = 50
    primes = segmented_sieve(low, high)
    print(f"Prime numbers between {low} and {high}:")
    print(primes)
    print("Total primes:", len(primes))
