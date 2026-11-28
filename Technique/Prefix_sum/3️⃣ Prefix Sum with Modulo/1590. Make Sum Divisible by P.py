class Solution:
    def minSubarray(self, nums, p):
        total = sum(nums)
        target = total % p
        if target == 0:
            return 0  # already divisible

        prefix = 0
        min_len = len(nums)
        seen = {0: -1}  # remainder -> last index

        for i, num in enumerate(nums):
            prefix = (prefix + num) % p
            needed = (prefix - target) % p
            if needed in seen:
                min_len = min(min_len, i - seen[needed])
            seen[prefix] = i

        return min_len if min_len < len(nums) else -1

# Example
nums = [3,1,4,2]
p = 6
s = Solution()
print(s.minSubarray(nums, p))  # Output: 1


# | Aspect               | Value                                                              |
# | -------------------- | ------------------------------------------------------------------ |
# | **Problem Type**     | Subarray / Prefix Sum / Modular Arithmetic                         |
# | **Array Type**       | Integer Array                                                      |
# | **Algorithm**        | Prefix Sum + HashMap                                               |
# | **Approach**         | Track prefix sum modulo `p`, find subarray with modulo = total % p |
# | **Technique**        | HashMap (remainder → last index)                                   |
# | **Time Complexity**  | O(n)                                                               |
# | **Space Complexity** | O(p)                                                               |
