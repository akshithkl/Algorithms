nums1 = [1,2,3,2,1]
nums2 = [3,2,1,4,7]

dp = [[0] * (len(nums1) + 1) for _ in range(len(nums2) + 1)]
print(dp)