def digital_root_naive(n: int) -> int:
    """
    Computes digital root by repeatedly summing digits until a single digit remains.

    Overall Time Complexity : O(d) or O(log n)
        - Inner loop runs across the digits of n in each pass: O(d)
        - Since digit sums drop exponentially, total work across passes is dominated
          by the first pass: O(d) + O(log d) + ... = O(d) where d = number of digits.
        Total Time = O(d)

    Overall Space Complexity: O(1)
        - Only scalar variables (digit_sum, n) are used.
        Total Space = O(1)
    """
    while n >= 10:                                      # Time: runs O(passes) iterations (typically <= 2 passes)
        digit_sum = 0                                   # Time: O(1), Space: O(1)
        while n > 0:                                    # Time: O(d) iterations per pass (d = number of digits)
            digit_sum += n % 10                         # Time: O(1), Space: O(1) -> extract last digit
            n //= 10                                    # Time: O(1), Space: O(1) -> remove last digit
        n = digit_sum                                   # Time: O(1), Space: O(1) -> repeat with new sum
    return n                                            # Output: O(1)


def digitalRoot(n: int) -> int:
    """
    Computes digital root in O(1) time using congruence modulo 9.

    Overall Time Complexity : O(1)
        - Check n == 0     : O(1)
        - Modulo 9 check   : O(1)
        - Return remainder : O(1)
        Total Time = O(1) + O(1) + O(1) = O(1)

    Overall Space Complexity: O(1)
        - No extra memory allocated.
        Total Space = O(1)
    """
    # Step 1: If given number is zero, its digit sum is also zero
    if n == 0:                                          # Time: O(1), Space: O(1)
        return 0                                        # Time: O(1)

    # Step 2: If result of modulo operation is zero, the digit sum is 9
    # (Since sum of digits of any non-zero multiple of 9 is 9, e.g., 9, 18, 27)
    if n % 9 == 0:                                      # Time: O(1), Space: O(1)
        return 9                                        # Time: O(1)

    # Step 3: For all other numbers, digital root is simply n % 9
    return n % 9                                        # Time: O(1), Space: O(1)


# ---------------------------------------------------
# 🧪 Driver Code
# ---------------------------------------------------

if __name__ == "__main__":
    n = 99999
    print(f"Number: {n}")
    print(f"Digital Root (Optimal O(1)): {digitalRoot(n)}")
    print(f"Digital Root (Naive O(d))  : {digital_root_naive(n)}")
