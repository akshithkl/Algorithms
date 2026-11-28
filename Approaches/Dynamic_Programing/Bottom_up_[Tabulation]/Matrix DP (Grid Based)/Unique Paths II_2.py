class Solution:
    def uniquePathsWithObstacles(self, grid):
        m, n = len(grid), len(grid[0])
        dp = [0] * n

        # Base case: start cell
        dp[0] = 1 if grid[0][0] == 0 else 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[j] = 0  # obstacle → no path
                elif j > 0:
                    dp[j] += dp[j - 1]  # left + top (dp[j] = top, dp[j-1] = left)

        return dp[-1]

grid = [[0,0,0],[0,1,0],[0,0,0]]
print(Solution().uniquePathsWithObstacles(grid))  # Output: 2

# | Metric           | Value   |
# | ---------------- | ------- |
# | Time Complexity  | O(m*n)  |
# | Space Complexity | O(n)    |
# Unique Paths II Problem
# dp unique paths with obstacles dp
# algorithm dp bottom up tabulation