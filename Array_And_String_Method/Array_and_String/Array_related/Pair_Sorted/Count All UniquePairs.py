def count_unique_pairs_sorted(nums, target):
    left = 0
    right = len(nums) - 1
    count = 0

    while left < right:
        s = nums[left] + nums[right]

        if s == target:
            count += 1
            left += 1
            right -= 1

            # Skip duplicates
            while left < right and nums[left] == nums[left - 1]:
                left += 1
            while left < right and nums[right] == nums[right + 1]:
                right -= 1

        elif s < target:
            left += 1
        else:
            right -= 1

    return count

nums = [1, 1, 2, 2, 3, 4]
target = 4
print(count_unique_pairs_sorted(nums, target))  # Output: 2

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Pair                         |
# | **Array Type**       | Sorted                       |
# | **Algorithm**        | Two Pointer                  |
# | **Approach**         | Expand–Shrink Window         |
# | **Technique**        | Two Pointer (Fixed Window)   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
