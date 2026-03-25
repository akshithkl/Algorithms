
#Merge Sort Algorithm (O(n log n))

def merge_sort(arr):
    if len(arr) <= 1:
        return arr  # Base case: A single element is already sorted

    # Step 1: Divide
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Step 2: Conquer (Merge the sorted halves)
    return merge(left_half, right_half)

def merge(left, right):
    sorted_array = []
    i = j = 0

    # Merge elements from left and right halves
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_array.append(left[i])
            i += 1
        else:
            sorted_array.append(right[j])
            j += 1

    # Add remaining elements
    sorted_array.extend(left[i:])
    sorted_array.extend(right[j:])
    
    return sorted_array

# Example Usage
arr = [8, 3, 5, 2, 9, 1]
sorted_arr = merge_sort(arr)
print("Sorted Array:", sorted_arr)
