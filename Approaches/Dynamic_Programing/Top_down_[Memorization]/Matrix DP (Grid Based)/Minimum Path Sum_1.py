class Solution:
    def minPathSum(self, grid):
        m, n = len(grid), len(grid[0])
        memo = {}

        def dfs(i, j):
            # base case
            if i == 0 and j == 0:
                return grid[0][0]
            if i < 0 or j < 0:
                return float('inf')

            # check memo
            if (i, j) in memo:
                return memo[(i, j)]

            # recursion: from top or left
            top = dfs(i - 1, j)
            left = dfs(i, j - 1)

            memo[(i, j)] = grid[i][j] + min(top, left)
            return memo[(i, j)]

        return dfs(m - 1, n - 1)

grid = [[1,3,1],[1,5,1],[4,2,1]]
print(Solution().minPathSum(grid))  # Output: 7

# | Metric           | Value  |
# | ---------------- | ------ |
# | Time Complexity  | O(m*n) |
# | Space Complexity | O(m*n) |
# Minimum Path Sum Problem
# dp minimum path sum dp
# algorithm dp top down memorization