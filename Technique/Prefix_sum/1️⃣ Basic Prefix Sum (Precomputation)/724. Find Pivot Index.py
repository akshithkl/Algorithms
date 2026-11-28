class Solution:
    def pivotIndex(self, nums):
        total = sum(nums)
        left_sum = 0

        for i, num in enumerate(nums):
            # Check if left sum equals right sum
            if left_sum == (total - left_sum - num):
                return i
            left_sum += num
        
        return -1

# Example
nums = [1,7,3,6,5,6]
s = Solution()
print(s.pivotIndex(nums))  # Output: 3

# | Aspect               | Value                                                                                  |
# | -------------------- | -------------------------------------------------------------------------------------- |
# | **Problem Type**     | Array / Prefix Sum / Equilibrium Index                                                 |
# | **Array Type**       | Integer Array                                                                          |
# | **Algorithm**        | Prefix Sum / Running Total                                                             |
# | **Approach**         | Maintain `left_sum` while iterating, check if `left_sum == total - left_sum - nums[i]` |
# | **Technique**        | Single pass, no extra space                                                            |
# | **Time Complexity**  | O(n) – iterate through array once                                                      |
# | **Space Complexity** | O(1) – constant extra space                                                            |
