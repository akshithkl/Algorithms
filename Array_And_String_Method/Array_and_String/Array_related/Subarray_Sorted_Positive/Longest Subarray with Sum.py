# Longest Subarray with Sum

def longest_subarray(nums, target):
    left = 0
    current_sum = 0
    max_length = 0

    for right in range(len(nums)):
        current_sum += nums[right]

        while current_sum > target:
            current_sum -= nums[left]
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length

nums = [1, 2, 3, 4, 5]
target = 9
print(longest_subarray(nums, target))  # Output: 3


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Subarray                     |
# | **Array Type**       | Positive numbers only        |
# | **Algorithm**        | Sliding Window               |
# | **Approach**         | Expand–Shrink Window         |
# | **Technique**        | Two Pointer (Dynamic Window) |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
