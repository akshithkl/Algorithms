class Solution(object):
    def findMaxAverage(self, nums, k):
   
        window = sum(nums[:k]) * 1.0 / k
        max_avg = window
        
        for i in range(k, len(nums)):
            window += nums[i] - nums[i-k]
            max_avg = max(max_avg, window * 1.0 / k)

        return max_avg
    
nums = [1,12,-5,-6,50,3]
k = 4
            
sol = Solution()
print(sol.findMaxAverage(nums, k))