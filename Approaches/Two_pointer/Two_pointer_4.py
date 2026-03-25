def two_sum_two_pointers(nums, target):
    # First, sort the array (if it's not already sorted)
    sorted_nums = sorted(enumerate(nums), key=lambda x: x[1])
    left = 0
    right = len(sorted_nums) - 1

    while left < right:
        current_sum = sorted_nums[left][1] + sorted_nums[right][1]
        if current_sum == target:
            return [sorted_nums[left][0], sorted_nums[right][0]]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return []

nums = [2, 7, 11, 15]
target = 9
result = two_sum_two_pointers(nums, target)
print(result)