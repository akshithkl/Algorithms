def pivotIndex(nums):
    total = sum(nums)
    left = 0

    for i in range(len(nums)):
        if left == total - left - nums[i]:
            return i     
        left += nums[i]

nums = [1,7,3,6,5,6]
print(pivotIndex(nums))  # Output: 3

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Balanced Array / Pivot Index |
# | **Array Type**       | Prefix Sum Array             |
# | **Algorithm**        | Prefix Sum                   |
# | **Approach**         | Running Sum Comparison       |
# | **Technique**        | Balance Left Sum = Right Sum |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
