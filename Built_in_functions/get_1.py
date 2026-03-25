# ❌ Without get() (risk of KeyError)

nums = [2,7,11,15]
target = 9
mp = {}

for i, num in enumerate(nums):
    if target - num in mp:
        print([mp[target - num], i])
    mp[num] = i
