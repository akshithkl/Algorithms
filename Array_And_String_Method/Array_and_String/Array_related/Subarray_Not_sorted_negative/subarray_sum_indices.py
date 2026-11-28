# Find Subarray With Sum = Target (Return Indices)

def subarray_sum_indices(nums, target):
    prefix_sum = 0
    hashmap = {0: -1}   # prefix_sum -> index

    for i in range(len(nums)):
        prefix_sum += nums[i]

        # Check if we have seen prefix_sum - target
        if prefix_sum - target in hashmap:
            return [hashmap[prefix_sum - target] + 1, i]

        hashmap[prefix_sum] = i

    return []

nums = [1, -1, 5, -2, 3]
target = 3
print(subarray_sum_indices(nums, target))  # Output: [0, 2]


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Find subarray with target sum and return indices |
# | **Array Type**       | Not sorted, can have negative numbers |
# | **Algorithm**        | Prefix Sum + Hashmap |
# | **Approach**         | Use hashmap to store prefix sum indices |
# | **Technique**        | Two-pass algorithm with hashmap |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
