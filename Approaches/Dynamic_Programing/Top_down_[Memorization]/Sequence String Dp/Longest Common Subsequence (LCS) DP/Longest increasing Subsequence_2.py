from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}

        def dfs(i, prev_val):
            # If we reached end of array
            if i == n:
                return 0

            if (i, prev_val) in memo:
                return memo[(i, prev_val)]

            # Choice 1: skip current number
            skip = dfs(i + 1, prev_val)

            # Choice 2: take current number if it is larger than prev_val
            take = 0
            if nums[i] > prev_val:
                take = 1 + dfs(i + 1, nums[i])

            memo[(i, prev_val)] = max(skip, take)
            return memo[(i, prev_val)]

        # Start with prev_val = -infinity (so first element can be chosen)
        return dfs(0, float("-inf"))



nums = [3, 4, -1, 0, 6, 2, 3]
print(Solution().lengthOfLIS(nums)) 
