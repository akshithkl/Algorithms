# 1️⃣ Basic Prefix Sum (Precomputation)
class Solution:
    def runningSum(self, nums):
        n = len(nums)

        # create prefix array
        prefix = [0] * n

        # first element
        prefix[0] = nums[0]

        # build running sum
        for i in range(1, n):
            prefix[i] = prefix[i - 1] + nums[i]

        return prefix

# Example Usage
nums = [1, 2, 3, 4]
solution = Solution()
print(solution.runningSum(nums))  # Output: [1, 3, 6, 10]


# 1️⃣ Basic Prefix Sum (Precomputation)

# Concept: Precompute running sums for fast sum queries in an array.

# LeetCode Problems:

# Problem	ID	Concept
# Running Sum of 1d Array	1480	Compute prefix sum array (basic)
# Range Sum Query - Immutable	303	Use prefix sum to answer sum queries efficiently
# Find Pivot Index	724	Use left/right prefix sums to find pivot