class Solution:
    def numSubarraysWithSum(self, nums, goal):
        prefix_sum = 0
        count = 0
        
        # normal dictionary instead of defaultdict
        seen = {0:1}

        for num in nums:
            prefix_sum += num

            # check if (prefix_sum - goal) exists
            need = prefix_sum - goal
            if need in seen:
                count += seen[need]

            # update frequency manually
            if prefix_sum in seen:
                seen[prefix_sum] += 1
            else:
                seen[prefix_sum] = 1

        return count


# Example
nums = [1,0,1,0,1]
goal = 2
s = Solution()
print(s.numSubarraysWithSum(nums, goal))   # Output: 4
# | Aspect               | Value                                                                    |
# | -------------------- | ------------------------------------------------------------------------ |
# | **Problem Type**     | Subarray / Prefix Sum / HashMap                                          |
# | **Array Type**       | Binary Array (0/1)                                                       |
# | **Algorithm**        | Prefix Sum + HashMap                                                     |
# | **Approach**         | Track prefix sums, count subarrays ending at current index with sum=goal |
# | **Technique**        | HashMap (Prefix Sum → Frequency)                                         |
# | **Time Complexity**  | O(n) – iterate once                                                      |
# | **Space Complexity** | O(n) – hashmap stores prefix sum frequencies                             |
