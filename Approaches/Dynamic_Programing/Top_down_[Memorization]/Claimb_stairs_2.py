class Solution:
    def minCostClimbingStairs(self, cost):
        n = len(cost)
        memo = {}

        def dp(i):
            # base case: reached or crossed the top
            if i >= n:
                return 0

            if i in memo:
                return memo[i]

            memo[i] = cost[i] + min(dp(i + 1), dp(i + 2))
            return memo[i]

        # start from step 0 or step 1
        return min(dp(0), dp(1))

cost = [ 5, 18, 4, 15, 6]
solution = Solution()
print(solution.minCostClimbingStairs(cost))  # Output: 10

# Time Complexity: O(n)
# Space Complexity: O(n)
