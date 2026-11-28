class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}

        def dfs(i):
            # Base cases
            if i == 0:
                return 1
            if i == 1:
                return 1

            # Check if already computed
            if i in memo:
                return memo[i]

            # Recurrence
            memo[i] = dfs(i - 1) + dfs(i - 2)
            return memo[i]

        return dfs(n)

n = 5
print(Solution().climbStairs(n))  # Output: 8

# Unbounded Knapsack DP - Climbing Stairs

# | Metric           | Value |
# | ---------------- | ----- |
# | Time Complexity  | O(n)  |
# | Space Complexity | O(n)  |
# Climbing Stairs Problem
# dp climbing stairs dp
