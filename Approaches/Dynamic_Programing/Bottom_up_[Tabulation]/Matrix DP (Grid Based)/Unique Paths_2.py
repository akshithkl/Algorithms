class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for _ in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j-1]
        return dp[-1]

m = 3
n = 7
print(Solution().uniquePaths(m, n))  # Output: 28

# | Metric           | Value |
# | ---------------- | ----- |
# | Time Complexity  | O(m*n)|
# | Space Complexity | O(n)  |

# Unique Paths Problem
# dp unique paths dp
# algorithm dp bottom up tabulation
# approaches dynamic programming