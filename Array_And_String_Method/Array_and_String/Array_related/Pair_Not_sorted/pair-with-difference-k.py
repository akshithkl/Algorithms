# Given an array of integers `nums` and an integer `k`, return `true` if there are two distinct indices `i` 
# and `j` in the array such that `nums[i] - nums[j] == k` or `nums[j] - nums[i] == k`, and `false` otherwise.
# Leetcode: https://leetcode.com/problems/pair-with-difference-k/description/

def pairWithDiff(nums, k):
    seen = set()

    for num in nums:
        if num - k in seen or num + k in seen:
            return True
        seen.add(num)

    return False

nums = [1, 5, 3, 4, 2]
k = 2
print(pairWithDiff(nums, k))  # Output: True


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Pair with Difference K       |
# | **Array Type**       | Not Sorted                   |
# | **Algorithm**        | Hash Set                     |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Hash Set (Check Neighbors)   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |


# This function checks if there are two numbers in the list `nums` that have a difference of `k`.
#  It uses a set to keep track of the numbers seen so far, allowing for O(1) average time complexity for lookups. 
# The overall time complexity is O(n) due to the single pass through the list, and the space complexity is also O(n) in the 
# worst case if all numbers are unique.