class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        
        prev2, prev1 = 1, 2
        for i in range(3, n + 1):
            curr = prev1 + prev2
            prev2, prev1 = prev1, curr
        
        return prev1

n = 5
print(Solution().climbStairs(n))  # Output: 8

# Unbounded Knapsack DP - Climbing Stairs
# | Metric           | Value |
# | ---------------- | ----- |
# | Time Complexity  | O(n)  |
# | Space Complexity | O(1)  |
# Climbing Stairs Problem
# dp climbing stairs dp
# algorithm dp bottom up tabulation
