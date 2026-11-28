class Solution:
    def uniquePathsWithObstacles(self, grid):
        m, n = len(grid), len(grid[0])
        memo = {}

        def dfs(i, j):
            # Out of bounds or obstacle
            if i < 0 or j < 0 or grid[i][j] == 1:
                return 0
            # Start cell
            if i == 0 and j == 0:
                return 1
            # Memoized result
            if (i, j) in memo:
                return memo[(i, j)]

            # Recurrence: from top + left
            memo[(i, j)] = dfs(i - 1, j) + dfs(i, j - 1)
            return memo[(i, j)]

        return dfs(m - 1, n - 1)

grid = [[0,0,0],[0,1,0],[0,0,0]]
print(Solution().uniquePathsWithObstacles(grid))  # Output: 2

# | Metric           | Value   |
# | ---------------- | ------- |
# | Time Complexity  | O(m*n)  |
# | Space Complexity | O(m*n)  |

# Unique Paths II Problem
# dp unique paths with obstacles dp
# algorithm dp top down memorization
