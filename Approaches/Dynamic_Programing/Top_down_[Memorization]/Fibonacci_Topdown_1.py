# Fibonacci Using Memoization (Top-Down Approach)
def fibonacci(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]

print(fibonacci(10))  # Fast execution

# ✔ Time Complexity: O(N) (Each number is calculated once)
# ✔ Space Complexity: O(N) (For memoization storage)