class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}

        def dfs(i, j):
            # Base case: reached bottom-right
            if i == m - 1 and j == n - 1:
                return 1

            # Out of bounds
            if i >= m or j >= n:
                return 0

            # Return cached result
            if (i, j) in memo:
                return memo[(i, j)]

            # Move right and down
            right = dfs(i, j + 1)
            down = dfs(i + 1, j)

            # Store result
            memo[(i, j)] = right + down
            return memo[(i, j)]

        return dfs(0, 0)

m = 3
n = 7
print(Solution().uniquePaths(m, n))  # Output: 28

# | Metric           | Value |
# | ---------------- | ----- |
# | Time Complexity  | O(m*n)|
# | Space Complexity | O(m*n)|

# Unique Paths Problem
# dp unique paths dp
# algorithm dp top down memorization
# approaches dynamic programming
