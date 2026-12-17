def recursive_gcd(a,b):  # will be converted to iterative due to tail call optimization
    if a == 0:
        return b
    
    return recursive_gcd(b%a, a)

def iterative_gcd(a,b):
    while a != 0:
        a, b = b%a, a
    
    return b

if __name__ == "__main__":
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "    ))
    if b < a:
        a, b = b, a
    print("The GCD of", a, "and", b, "is", iterative_gcd(a,b))