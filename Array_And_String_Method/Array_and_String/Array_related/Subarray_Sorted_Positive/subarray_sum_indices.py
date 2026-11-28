def subarray_sum_indices(nums, target):
    left = 0
    current_sum = 0

    for right in range(len(nums)):
        current_sum += nums[right]

        while current_sum > target:
            current_sum -= nums[left]
            left += 1

        if current_sum == target:
            return [left, right]

    return []

nums = [1, 2, 3, 4, 5]
target = 9
print(subarray_sum_indices(nums, target))  # Output: [2, 4]

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Subarray                     |
# | **Array Type**       | Positive numbers only        |
# | **Algorithm**        | Sliding Window               |
# | **Approach**         | Expand–Shrink Window         |
# | **Technique**        | Two Pointer (Dynamic Window) |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
