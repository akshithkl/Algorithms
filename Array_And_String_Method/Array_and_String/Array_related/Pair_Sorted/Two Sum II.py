# 1️⃣ Return Indices (Two Sum II – Sorted)

def two_sum_sorted_indices(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            return [left, right]

        elif current_sum < target:
            left += 1   # need bigger sum

        else:
            right -= 1  # need smaller sum

    return []

nums = [2, 7, 11, 15]
target = 9
print(two_sum_sorted_indices(nums, target))  # Output: [0, 1]

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Pair                         |
# | **Array Type**       | Sorted                       |
# | **Algorithm**        | Two Pointer                  |
# | **Approach**         | Expand–Shrink Window         |
# | **Technique**        | Two Pointer (Fixed Window)   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
