def two_sum_sorted_values(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        s = nums[left] + nums[right]

        if s == target:
            return [nums[left], nums[right]]

        elif s < target:
            left += 1
        else:
            right -= 1

    return []


nums = [2, 7, 11, 15]
target = 9
print(two_sum_sorted_values(nums, target))  # Output: [2, 7]

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Pair                         |
# | **Array Type**       | Sorted                       |
# | **Algorithm**        | Two Pointer                  |
# | **Approach**         | Expand–Shrink Window         |
# | **Technique**        | Two Pointer (Fixed Window)   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
