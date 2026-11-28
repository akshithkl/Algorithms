class Solution:
    def minPathSum(self, grid):
        m, n = len(grid), len(grid[0])
        dp = [float('inf')] * n
        dp[0] = 0
        
        for i in range(m):
            new_dp = [float('inf')] * n
            for j in range(n):
                if i == 0 and j == 0:
                    new_dp[j] = grid[0][0]
                else:
                    up = dp[j] if i > 0 else float('inf')
                    left = new_dp[j-1] if j > 0 else float('inf')
                    new_dp[j] = grid[i][j] + min(up, left)
            dp = new_dp
        return dp[-1]

grid = [[1,3,1],[1,5,1],[4,2,1]]
print(Solution().minPathSum(grid))  # Output: 7

# matrix dp minimum path sum dp

# | Metric           | Value |
# | ---------------- | ----- |
# | Time Complexity  | O(m*n)|
# | Space Complexity | O(n)  |
# Minimum Path Sum Problem
# dp minimum path sum dp
