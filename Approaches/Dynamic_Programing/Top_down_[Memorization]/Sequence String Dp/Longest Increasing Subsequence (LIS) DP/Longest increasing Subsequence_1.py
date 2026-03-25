
class Solution:
    def lengthOfLIS(self, nums):
        n = len(nums)
        memo = {}   # key: (i, prev_index) → value: LIS length

        def dfs(i, prev_index):
            if i == n:
                return 0

            if (i, prev_index) in memo:
                return memo[(i, prev_index)]

            # Option 1: skip nums[i]
            not_take = dfs(i + 1, prev_index)

            # Option 2: take nums[i] if it's greater than previous
            take = 0
            if prev_index == -1 or nums[i] > nums[prev_index]:
                take = 1 + dfs(i + 1, i)

            memo[(i, prev_index)] = max(take, not_take)
            return memo[(i, prev_index)]

        return dfs(0, -1)

nums = [3, 4, -1, 0, 6, 2, 3]
print(Solution().lengthOfLIS(nums)) 

# Output: 4 ([−1, 0, 2, 3])

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n²)             |
# | **Space Complexity** | O(n²)             |
# Longest Increasing Subsequence Problem
#  dp lis dp
# algorithm dp top down memorization
# approaches dynamic programming
#  technique dynamic programming
#  technique greedy
#  technique depth first search
