def backtrack(nums, path=[]):
    if len(path) == len(nums):
        print(path)
        return  
    for num in nums:
        if num not in path:
            backtrack(nums, path+[num])  

backtrack([1, 2, 3])


# ✅ Time Complexity:
# Still builds all n! permutations.

# Each one takes O(n) time to construct.

# 🔹 Time = O(n × n!) (same as Version 1)

# ✅ Space Complexity:
# Recursion depth = O(n)

# A new list is created on every call using path + [num]

# Up to n! permutations

# Each call creates a list of up to size n

# 🔹 Total Space = O(n²) in the worst case


# | Metric            Version 2 (`path + [num]`)  |
# | ---------------- | -------------------------- |
# | Time Complexity  | O(n × n!)                  |
# | Space Complexity | O(n²) ❌ Less efficient    |



