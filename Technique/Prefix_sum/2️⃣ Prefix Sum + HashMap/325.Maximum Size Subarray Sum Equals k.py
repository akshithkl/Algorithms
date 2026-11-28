class Solution:
    def maxSubArrayLen(self, nums, k):
        prefix_sum = 0
        max_len = 0
        seen = {0: -1}  # prefix_sum : first_index

        for i, num in enumerate(nums):
            prefix_sum += num

            if prefix_sum == k:
                max_len = i + 1  # subarray from index 0

            if (prefix_sum - k) in seen:
                max_len = max(max_len, i - seen[prefix_sum - k])

            if prefix_sum not in seen:
                seen[prefix_sum] = i  # store first occurrence only

        return max_len

# Example
nums = [1, -1, 1, -1,5, -2, 3]
k = 3
s = Solution()
print(s.maxSubArrayLen(nums, k))  # Output: 4

# | Aspect               | Value                                                                      |
# | -------------------- | -------------------------------------------------------------------------- |
# | **Problem Type**     | Subarray / Prefix Sum / HashMap                                            |
# | **Array Type**       | Integer Array                                                              |
# | **Algorithm**        | Prefix Sum + HashMap                                                       |
# | **Approach**         | Track running prefix sum, store first occurrence, check `(prefix_sum - k)` |
# | **Technique**        | HashMap (Prefix Sum → First Index)                                         |
# | **Time Complexity**  | O(n) – iterate once                                                        |
# | **Space Complexity** | O(n) – hashmap stores prefix sums                                          |
