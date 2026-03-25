
class Solution:
    def minCostClimbingStairs(self, cost):
        n = len(cost)
        memo = {}

        def dp(i):
            if i < 0:
                return 0
            if i in memo:
                return memo[i]
            
            memo[i] = cost[i] + min(dp(i - 1), dp(i - 2))
            return memo[i]
        
        return min(dp(n-1), dp(n-2))

cost = [ 5, 18, 4, 15, 6]
solution = Solution()
print(solution.minCostClimbingStairs(cost))  # Output: 10