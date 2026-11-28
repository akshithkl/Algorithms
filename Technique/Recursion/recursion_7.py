#  Fibonacci Series (Simple Recursion)

def fibonacci(n):
    if n == 0 or n == 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(5))  # Output: 5


# Time Complexity: O(2^n) ➔ (very slow for large n because it recalculates a lot)

# Space Complexity: O(n) ➔ (because recursion depth is proportional to n)