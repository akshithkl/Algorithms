def backtrack(nums, path=[]):
    if len(path) == len(nums):
        print(path)
        return  
    for num in nums:
        if num not in path:
            path.append(num)
            backtrack(nums, path)
            path.pop()
            
            
backtrack([1, 2, 3])



# ✅ Time Complexity:
# For n elements:

# Number of permutations = n!

# Each permutation takes O(n) time to construct (and print)

# So, Time = O(n × n!)

# ✅ Space Complexity:
# Recursion depth = n → O(n)

# path is mutated in place, not copied.

# No extra lists created.

# 🔹 Total Space = O(n) (call stack + path)

# | Metric           | Version 1 (`append/pop`) |
# | ---------------- | ------------------------ | 
# | Time Complexity  | O(n × n!)                | 
# | Space Complexity | O(n) ✅ Efficient        |