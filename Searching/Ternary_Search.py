def ternary_search(arr, left, right, target):
    if right >= left:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3

        if arr[mid1] == target:
            return mid1
        if arr[mid2] == target:
            return mid2

        if target < arr[mid1]:
            return ternary_search(arr, left, mid1 - 1, target)
        elif target > arr[mid2]:
            return ternary_search(arr, mid2 + 1, right, target)
        else:
            return ternary_search(arr, mid1 + 1, mid2 - 1, target)
    
    return -1  # Target not found

# Example
arr = [10, 20, 30, 40, 50, 60, 70, 80]
target = 30
print("Index:", ternary_search(arr, 0, len(arr) - 1, target))  # Output: 2


# Best Case (O(1)), Worst Case (O(log₃ n))
# Similar to binary search but divides the array into three parts instead of two.
# Used for: Sorted lists.
