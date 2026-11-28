class Solution:
    def uniquePathsWithObstacles(self, grid):
        m, n = len(grid), len(grid[0])
        dp = [[0] * n for _ in range(m)]
        
        # base case
        dp[0][0] = 1 if grid[0][0] == 0 else 0
        
        # fill dp table
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 0
                else:
                    if i > 0:
                        dp[i][j] += dp[i-1][j]
                    if j > 0:
                        dp[i][j] += dp[i][j-1]
        
        return dp[m-1][n-1]

grid = [[0,0,0],[0,1,0],[0,0,0]]
print(Solution().uniquePathsWithObstacles(grid))  # Output: 2

# | Metric           | Value   |
# | ---------------- | ------- |
# | Time Complexity  | O(m*n)  |
# | Space Complexity | O(m*n)  |
# Unique Paths II Problem
# dp unique paths with obstacles dp
# algorithm dp bottom up tabulation
# unique paths with obstacles dp
