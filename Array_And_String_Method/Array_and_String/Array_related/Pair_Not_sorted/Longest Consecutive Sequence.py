def longestConsecutive(nums):
    num_set = set(nums)
    longest = 0

    for num in num_set:
        if num - 1 not in num_set:
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)

    return longest

nums = [100, 4, 200, 1, 3, 2]
print(longestConsecutive(nums))  # Output: 4


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Longest Consecutive Sequence |
# | **Array Type**       | Not Sorted                   |
# | **Algorithm**        | Hash Set                     |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Hash Set (Check Neighbors)   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
