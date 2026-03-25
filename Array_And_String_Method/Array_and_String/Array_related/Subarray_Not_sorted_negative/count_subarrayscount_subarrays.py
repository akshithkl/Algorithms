# Count Total Subarrays With Sum = Target


def count_subarrays(nums, target):
    prefix_sum = 0
    hashmap = {0: 1}   # prefix_sum -> frequency
    count = 0

    for num in nums:
        prefix_sum += num

        if prefix_sum - target in hashmap:
            count += hashmap[prefix_sum - target]

        hashmap[prefix_sum] = hashmap.get(prefix_sum, 0) + 1

    return count

nums = [1, -1, 5, -2, 3]
target = 3
print(count_subarrays(nums, target))  # Output: 3

#  hashmap[prefix_sum] = hashmap.get(prefix_sum, 0) + 1

# manual ConnectionAbortedError

#  if prefix_sum in hashmap:
#             hashmap[prefix_sum] += 1
#         else:
#             hashmap[prefix_sum] = 1



# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Count subarrays with target sum |
# | **Array Type**       | Not sorted, can have negative numbers |
# | **Algorithm**        | Prefix Sum + Hashmap |
# | **Approach**         | Use hashmap to store prefix sum frequencies |
# | **Technique**        | Two-pass algorithm with hashmap |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
