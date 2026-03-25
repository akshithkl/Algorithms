def two_pointers(arr, target):
    left, right = 0, len(arr) - 1  

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return (left, right)  
        elif current_sum < target:
            left += 1  
        else:
            right -= 1  

    return None  

arr = [1, 2, 3, 4, 5, 6]
target = 9
print(two_pointers(arr, target))  # Output: (2, 5)