def min_subarray_length(arr, S):
    left = 0
    min_length = float('inf')
    current_sum = 0

    for right in range(len(arr)):
        current_sum += arr[right]

        while current_sum >= S:
            min_length = min(min_length, right - left + 1)
            current_sum -= arr[left]
            left += 1

    return min_length if min_length != float('inf') else 0

# Example
arr = [2, 3, 1, 2, 4, 3]
S = 7
print(min_subarray_length(arr, S))  # Output: 2 (subarray [4, 3])
