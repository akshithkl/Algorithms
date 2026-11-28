# 1️⃣ Equal Sum of Two Parts (Pivot Index)

class Solution:
    def pivotIndex(self, nums):
        total_sum = sum(nums)   # sum of entire array
        left_sum = 0

        for i in range(len(nums)):
            # right sum calculation
            right_sum = total_sum - left_sum - nums[i]

            if left_sum == right_sum:
                return i

            # update left sum
            left_sum += nums[i]

        return -1
    
nums = [1, 7, 3, 6, 5, 6]
solution = Solution()
print(solution.pivotIndex(nums))  # Output: 3