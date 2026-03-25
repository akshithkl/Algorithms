class Solution:
    def maxCoins(self, nums):
        nums = [1] + nums + [1]
        n = len(nums)
        dp = [[0] * n for _ in range(n)]
        
        # len = distance between i and j
        for length in range(2, n):        # start from 2 since j - i >= 2  # ① length of interval
            for i in range(0, n - length):  # ② start index
                j = i + length            # ③ end index
                for k in range(i + 1, j):  # ④ partition point  # ④ choose balloon to burst last 
                    coins = nums[i] * nums[k] * nums[j] + dp[i][k] + dp[k][j]  
                    dp[i][j] = max(dp[i][j], coins)
        
        return dp[0][n - 1]

nums = [3,1,5,8]
print(Solution().maxCoins(nums))  # Output: 167

# Partition DP (Interval DP) Problem

# | Metric           | Value    |
# | ---------------- | -------- |
# | Time Complexity  | O(n^3)   |
# | Space Complexity | O(n^2)   |

# Burst Balloons Problem
# dp burst balloons dp
# algorithm dp bottom up tabulation
