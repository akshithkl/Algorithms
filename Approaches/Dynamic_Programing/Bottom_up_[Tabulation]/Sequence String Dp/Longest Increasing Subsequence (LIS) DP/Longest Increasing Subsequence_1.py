class Solution:
    def lengthOfLIS(self, nums):
        n = len(nums)
        dp = [1] * n  # each element itself is a subsequence

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)

nums = [3, 4, -1, 0, 6, 2, 3]
print(Solution().lengthOfLIS(nums))  # Output: 4 ([−1, 0, 2, 3])

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n²)             |
# | **Space Complexity** | O(n)              |

# Longest Increasing Subsequence Problem
#  dp lis dp
# algorithm dp bottom up tabulation
# approaches dynamic programming
#  technique dynamic programming
#  technique greedy
