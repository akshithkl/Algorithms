# Climbing Stairs (Fibonacci Variant)

def climbStairs(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 2:
        return n  # 1 step: 1 way, 2 steps: 2 ways
    memo[n] = climbStairs(n-1, memo) + climbStairs(n-2, memo)
    return memo[n]

print(climbStairs(5))  # Output: 8
