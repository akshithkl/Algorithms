class Solution:
    def maxSubArray(self, nums):
        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            # Either start new subarray or extend previous one
            current_sum = max(nums[i], current_sum + nums[i])
            
            # Update global maximum
            max_sum = max(max_sum, current_sum)

        return max_sum

nums = [-2,1,-3,4,-1,2,1,-5,4]
solution = Solution()
print(solution.maxSubArray(nums))  # Output: 6 (subarray [4,-1,2,1])


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Maximum Subarray Sum         |
# | **Array Type**       | Integer Array                |
# | **Algorithm**        | Kadane's Algorithm           |
# | **Approach**         | Dynamic Programming          |
# | **Technique**        | Greedy Approach              |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
