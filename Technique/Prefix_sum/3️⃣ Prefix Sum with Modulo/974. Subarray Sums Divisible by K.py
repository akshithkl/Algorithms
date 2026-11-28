# 3️⃣ Prefix Sum with Modulo
class Solution:
    def subarraysDivByK(self, nums, k):
        prefix = 0
        count = 0
        
        # remainder frequency map
        seen = {0: 1}

        for num in nums:
            prefix += num

            # remainder
            rem = prefix % k

            # handle negative remainder
            if rem < 0:
                rem += k

            # if same remainder seen before
            if rem in seen:
                count += seen[rem]

            # update frequency
            # seen[rem] = seen.get(rem, 0) + 1
            if rem in seen:
                seen[rem] += 1
            else:
                seen[rem] = 1

        return count
    
nums = [4,5,0,-2,-3,1]
k = 5
s = Solution()
print(s.subarraysDivByK(nums, k))


# | Aspect               | Value                                                                                                         |
# | -------------------- | ------------------------------------------------------------------------------------------------------------- |
# | **Problem Type**     | Subarray / Prefix Sum / Modular Arithmetic                                                                    |
# | **Array Type**       | Integer Array                                                                                                 |
# | **Algorithm**        | Prefix Sum + HashMap                                                                                          |
# | **Approach**         | Maintain running prefix sum modulo `k`, use hashmap to count remainders, add frequency when remainder repeats |
# | **Technique**        | HashMap (Remainder → Frequency)                                                                               |
# | **Time Complexity**  | O(n) – single pass over array                                                                                 |
# | **Space Complexity** | O(min(n, k)) – hashmap stores remainders                                                                      |
