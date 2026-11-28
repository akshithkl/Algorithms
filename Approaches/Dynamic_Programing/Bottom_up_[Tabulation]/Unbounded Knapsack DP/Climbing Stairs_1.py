class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        
        dp = [0] * (n + 1)
        dp[0], dp[1], dp[2] = 1, 1, 2  # Base cases
        
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        
        return dp[n]

n = 5
print(Solution().climbStairs(n))  # Output: 8

# Unbounded Knapsack DP - Climbing Stairs

# | Metric           | Value |
# | ---------------- | ----- |
# | Time Complexity  | O(n)  |
# | Space Complexity | O(n)  |
# Climbing Stairs Problem
# dp climbing stairs dp
# algorithm dp bottom up tabulation
# approaches dynamic programming
# approaches dynamic programming unbounded knapsack
