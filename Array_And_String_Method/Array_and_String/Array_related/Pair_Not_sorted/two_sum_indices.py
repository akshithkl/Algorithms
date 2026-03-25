def two_sum_indices(nums, target):
    hashmap = {}  # value -> index

    for i in range(len(nums)):
        need = target - nums[i]

        # Step 1: Check first
        if need in hashmap:
            return [hashmap[need], i]

        # Step 2: Then store
        hashmap[nums[i]] = i

    return []

nums = [2, 7, 11, 15]
target = 9
print(two_sum_indices(nums, target))  # Output: [0, 1]

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Two Sum Indices              |
# | **Array Type**       | Not Sorted                   |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Hash Map (Value -> Index)    |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
