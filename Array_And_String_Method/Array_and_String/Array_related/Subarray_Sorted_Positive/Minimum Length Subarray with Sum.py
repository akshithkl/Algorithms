# Minimum Length Subarray with Sum ≥ Target

def min_subarray_length(nums, target):
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(len(nums)):
        current_sum += nums[right]

        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return 0 if min_length == float('inf') else min_length

nums = [2, 3, 1, 2, 4, 3]
target = 7
print(min_subarray_length(nums, target))  # Output: 2


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Subarray                     |
# | **Array Type**       | Positive numbers only        |
# | **Algorithm**        | Sliding Window               |
# | **Approach**         | Expand–Shrink Window         |
# | **Technique**        | Two Pointer (Dynamic Window) |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
