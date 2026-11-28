# ✅ Using get() (SAFE & CLEAN)

from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}

        for i, num in enumerate(nums):
            index = mp.get(target - num)
            if index is not None:
                return [index, i]
            mp[num] = i

nums = [2,7,11,15]
target = 19
print(Solution().twoSum(nums, target))