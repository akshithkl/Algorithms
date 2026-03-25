def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    
    while left < right:
        curr_sum = arr[left] + arr[right]
        if curr_sum == target:
            return (left, right)
        elif curr_sum < target:
            left += 1
        else:
            right -= 1
    
    return None  # No such pair found

# Example Usage
arr = [1, 2, 3, 4, 6]
target = 6
print(two_sum_sorted(arr, target))  # Output: (1, 3)  (since 2+4 = 6)



# Time Complexity: 
#  𝑂(𝑁) (Better than 𝑂(𝑁2)brute force)