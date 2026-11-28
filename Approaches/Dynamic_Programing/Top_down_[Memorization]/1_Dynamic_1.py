# DP Using Memoization (Top-Down Approach)

def fibonacci_memo(n, memo={}):
    if n in memo:
        return memo[n]  # Return cached value
    
    if n <= 1:
        return n  # Base case
    
    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)  # Store result
    return memo[n]

# Example Usage
print(fibonacci_memo(10))  # Output: 55
