# 3️⃣ Prefix Sum with Modulo
def checkSubarraySum(nums, k):
    remainder_map = {0: -1}   # remainder : index
    prefix_sum = 0

    for i in range(len(nums)):
        prefix_sum += nums[i]

        if k != 0:
            remainder = prefix_sum % k
        else:
            remainder = prefix_sum

        if remainder in remainder_map:
            # subarray length must be >= 2
            if i - remainder_map[remainder] > 1:
                return True
        else:
            remainder_map[remainder] = i

    return False


# nums = [6,6]
nums = [23,2,4,6,7]
k = 6
print(checkSubarraySum(nums, k))


# | Aspect               | Value                                                                                     |
# | -------------------- | ----------------------------------------------------------------------------------------- |
# | **Problem Type**     | Subarray / Prefix Sum / Modular Arithmetic                                                |
# | **Array Type**       | Integer Array                                                                             |
# | **Algorithm**        | Prefix Sum + HashMap                                                                      |
# | **Approach**         | Store prefix sum modulo `k` in a hashmap, check for repeated remainders with distance ≥ 2 |
# | **Technique**        | HashMap (Remainder → Index)                                                               |
# | **Time Complexity**  | O(n) – single pass over array                                                             |
# | **Space Complexity** | O(min(n, k)) – hashmap stores remainders                                                  |
