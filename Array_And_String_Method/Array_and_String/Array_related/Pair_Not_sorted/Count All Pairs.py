def countPairs(nums, target):
    hashmap = {}
    count = 0

    for num in nums:
        need = target - num

        if need in hashmap:
            count += hashmap[need]

        hashmap[num] = hashmap.get(num, 0) + 1

    return count

nums = [1, 1, 2, 2, 3]
target = 4
print(countPairs(nums, target))  # Output: 2


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Pair                         |
# | **Array Type**       | Not Sorted                   |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Hash Map (Counting)          |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
