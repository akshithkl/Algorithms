# Example: Fibonacci Using Iteration (Bottom-Up)

def fibonacci_iter(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print(fibonacci_iter(10))  # Fastest approach

# ✔ Time Complexity: O(N)
# ✔ Space Complexity: O(1) (No recursion stack, only two variables used)