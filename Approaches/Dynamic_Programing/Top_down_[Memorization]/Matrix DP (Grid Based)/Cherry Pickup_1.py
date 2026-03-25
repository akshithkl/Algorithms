class Solution:
    def cherryPickup(self, grid):
        n = len(grid)
        memo = {}

        def dfs(r1, c1, r2):
            c2 = r1 + c1 - r2  # total steps equal for both
            
            # boundary or thorn check
            if (r1 >= n or c1 >= n or r2 >= n or c2 >= n or 
                grid[r1][c1] == -1 or grid[r2][c2] == -1):
                return float('-inf')
            
            # destination
            if r1 == c1 == n-1:
                return grid[r1][c1]
            
            if (r1, c1, r2) in memo:
                return memo[(r1, c1, r2)]
            
            # collect cherries
            cherries = grid[r1][c1]
            if (r1, c1) != (r2, c2):
                cherries += grid[r2][c2]
            
            # explore next 4 move combinations
            best = max(
                dfs(r1+1, c1, r2+1),  # both down
                dfs(r1, c1+1, r2),    # A right, B down
                dfs(r1+1, c1, r2),    # A down, B right
                dfs(r1, c1+1, r2+1)   # both right
            )
            
            cherries += best
            memo[(r1, c1, r2)] = cherries
            return cherries
        
        res = dfs(0, 0, 0)
        return max(0, res)

grid = [[0,1,-1],[1,0,-1],[1,1,1]]
print(Solution().cherryPickup(grid))  # Output: 5

# | Metric           | Value   |
# | ---------------- | ------- |
# | Time Complexity  | O(n^3)  |
# | Space Complexity | O(n^3)  |
# Cherry Pickup Problem
# dp cherry pickup dp
# algorithm dp top down memorization
