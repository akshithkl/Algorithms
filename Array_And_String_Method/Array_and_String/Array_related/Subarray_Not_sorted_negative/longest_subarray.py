def longest_subarray(nums, target):
    prefix_sum = 0
    hashmap = {}
    max_length = 0

    for i in range(len(nums)):
        prefix_sum += nums[i]

        if prefix_sum == target:
            max_length = i + 1

        if prefix_sum - target in hashmap:
            max_length = max(max_length, i - hashmap[prefix_sum - target])

        if prefix_sum not in hashmap:
            hashmap[prefix_sum] = i

    return max_length

nums = [1, -1, 5, -2, 3]
target = 3
print(longest_subarray(nums, target))  # Output: 4


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Longest subarray with target sum |
# | **Array Type**       | Not sorted, can have negative numbers |
# | **Algorithm**        | Prefix Sum + Hashmap |
# | **Approach**         | Use hashmap to store prefix sum indices |
# | **Technique**        | Two-pass algorithm with hashmap |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
