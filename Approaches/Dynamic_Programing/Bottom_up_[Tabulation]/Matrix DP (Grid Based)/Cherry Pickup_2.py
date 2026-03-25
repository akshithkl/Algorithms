class Solution:
    def cherryPickup(self, grid):
        n = len(grid)
        NEG_INF = float('-inf')
        
        # Initialize 3D DP array
        dp = [[[NEG_INF] * n for _ in range(n)] for _ in range(n)]
        dp[n-1][n-1][n-1] = grid[n-1][n-1]
        
        # fill from bottom-right to top-left
        for r1 in reversed(range(n)):
            for c1 in reversed(range(n)):
                for r2 in reversed(range(n)):
                    c2 = r1 + c1 - r2
                    if c2 < 0 or c2 >= n:
                        continue
                    
                    if grid[r1][c1] == -1 or grid[r2][c2] == -1:
                        continue
                    
                    if r1 == n-1 and c1 == n-1:
                        continue  # already base case
                    
                    best_next = NEG_INF
                    
                    # try all 4 move combinations
                    for dr1, dc1 in [(1, 0), (0, 1)]:
                        for dr2, dc2 in [(1, 0), (0, 1)]:
                            nr1, nc1 = r1 + dr1, c1 + dc1
                            nr2, nc2 = r2 + dr2, c2 + dc2
                            if nr1 < n and nr2 < n and nc1 < n and nc2 < n:
                                best_next = max(best_next, dp[nr1][nc1][nr2])
                    
                    if best_next == NEG_INF:
                        continue
                    
                    cherries = grid[r1][c1]
                    if (r1, c1) != (r2, c2):
                        cherries += grid[r2][c2]
                    
                    dp[r1][c1][r2] = cherries + best_next
        
        return max(0, dp[0][0][0])

grid = [[0,1,-1],[1,0,-1],[1,1,1]]
print(Solution().cherryPickup(grid))  # Output: 5

# | Metric           | Value   |
# | ---------------- | ------- |
# | Time Complexity  | O(n^3)  |
# | Space Complexity | O(n^3)  |
# Cherry Pickup Problem
# dp cherry pickup dp
# algorithm dp bottom up tabulation
