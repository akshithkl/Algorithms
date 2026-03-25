# Factorial of a number

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))  # Output: 120


# Time Complexity: O(n)

# Space Complexity: O(n) (because each call is stored in the call stack)