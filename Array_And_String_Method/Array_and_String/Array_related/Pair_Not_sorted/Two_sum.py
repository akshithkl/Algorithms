def twoSum(nums, target):
    hashmap = {}

    for i in range(len(nums)):
        need = target - nums[i]

        if need in hashmap:
            return [hashmap[need], i]

        hashmap[nums[i]] = i

    return []

nums = [2, 7, 11, 15]
target = 9
print(twoSum(nums, target))  # Output: [0, 1]

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Two Sum                      |
# | **Array Type**       | Not Sorted                   |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Hash Map (Value -> Index)    |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
