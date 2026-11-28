# Brute Force Subset Sum Problem using Recursion
# Time Complexity: O(2^n) - In the worst case, each element has two possibilities (include or exclude), leading to 2^n recursive calls.
# Space Complexity: O(n) - Maximum recursion depth is n.


def is_subset_sum(arr, n, target):
    if target == 0:
        return True
    if n == 0:
        return False
    
    if arr[n-1] > target:
        return is_subset_sum(arr, n-1, target)
    
    return is_subset_sum(arr, n-1, target) or is_subset_sum(arr, n-1, target - arr[n-1])

# Example Usage
arr = [3, 34, 4, 12, 5, 2]
target = 9
n = len(arr)

if is_subset_sum(arr, n, target):
    print("Subset with given sum exists")
else:
    print("No subset found")
