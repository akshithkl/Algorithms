# Brute Force Maximum Subarray Sum
# Time Complexity: O(n^3) - Two nested loops (O(n^2)) and summing a subarray takes O(n) in the worst case.
# Space Complexity: O(1) - Only a few extra variables are used.

def max_subarray_sum(arr):
    n = len(arr)
    max_sum = float('-inf')
    
    for i in range(n):
        for j in range(i, n):
            current_sum = sum(arr[i:j+1])
            max_sum = max(max_sum, current_sum)
    
    return max_sum

# Example
arr = [-2, -3, 4, -1, -2, 1, 5, -3]
print("Maximum Subarray Sum:", max_subarray_sum(arr))
