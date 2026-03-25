def pair_exists_sorted(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        s = nums[left] + nums[right]

        if s == target:
            return True
        elif s < target:
            left += 1
        else:
            right -= 1

    return False

nums = [1, 2, 3, 4, 5]
target = 9
print(pair_exists_sorted(nums, target))  # Output: True

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Pair                         |
# | **Array Type**       | Sorted                       |
# | **Algorithm**        | Two Pointer                  |
# | **Approach**         | Expand–Shrink Window         |
# | **Technique**        | Two Pointer (Fixed Window)   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |
