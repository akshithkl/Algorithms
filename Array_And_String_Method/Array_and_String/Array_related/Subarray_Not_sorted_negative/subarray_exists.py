# Just Check If Subarray Exists

def subarray_exists(nums, target):
    prefix_sum = 0
    seen = {0}

    for num in nums:
        prefix_sum += num

        if prefix_sum - target in seen:
            return True

        seen.add(prefix_sum)

    return False

nums = [1, -1, 5, -2, 3]
target = 3
print(subarray_exists(nums, target))  # Output: True


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Check if subarray exists with target sum |
# | **Array Type**       | Not sorted, can have negative numbers |
# | **Algorithm**        | Prefix Sum + Hashmap |
# | **Approach**         | Use hashmap to store prefix sum values |
# | **Technique**        | Two-pass algorithm with hashmap |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
