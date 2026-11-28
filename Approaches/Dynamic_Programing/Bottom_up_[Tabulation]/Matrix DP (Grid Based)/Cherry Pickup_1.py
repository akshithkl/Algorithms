class Solution:
    def cherryPickup(self, grid):
        n = len(grid)
        NEG_INF = float('-inf')
        
        # dp[r1][r2]: max cherries when both have taken k steps
        dp = [[NEG_INF] * n for _ in range(n)]
        dp[0][0] = grid[0][0]
        
        # iterate over all possible step counts
        for k in range(1, 2 * n - 1):
            new_dp = [[NEG_INF] * n for _ in range(n)]
            
            for r1 in range(max(0, k - (n - 1)), min(n, k + 1)):
                for r2 in range(max(0, k - (n - 1)), min(n, k + 1)):
                    c1, c2 = k - r1, k - r2
                    
                    # bounds or thorn check
                    if c1 >= n or c2 >= n or grid[r1][c1] == -1 or grid[r2][c2] == -1:
                        continue
                    
                    # collect cherries
                    curr = grid[r1][c1]
                    if r1 != r2:
                        curr += grid[r2][c2]
                    
                    best_prev = max(
                        dp[r1][r2],           # both from left
                        dp[r1-1][r2] if r1 > 0 else NEG_INF,   # A from up
                        dp[r1][r2-1] if r2 > 0 else NEG_INF,   # B from up
                        dp[r1-1][r2-1] if r1 > 0 and r2 > 0 else NEG_INF  # both from up
                    )
                    
                    if best_prev != NEG_INF:
                        new_dp[r1][r2] = curr + best_prev
            
            dp = new_dp
        
        return max(0, dp[n-1][n-1])

grid = [[0,1,-1],[1,0,-1],[1,1,1]]
print(Solution().cherryPickup(grid))  # Output: 5

# | Metric           | Value   |
# | ---------------- | ------- |
# | Time Complexity  | O(n^3)  |
# | Space Complexity | O(n^2)  |
# Cherry Pickup Problem
# dp cherry pickup dp
# algorithm dp bottom up tabulation
