class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[1] * n for _ in range(m)]  # initialize all with 1

        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]

        return dp[m-1][n-1]

m = 3
n = 7
print(Solution().uniquePaths(m, n))  # Output: 28

# | Metric           | Value |
# | ---------------- | ----- |
# | Time Complexity  | O(m*n)|
# | Space Complexity | O(m*n)|
# Unique Paths Problem
# dp unique paths dp
# algorithm dp bottom up tabulation
# approaches dynamic programming