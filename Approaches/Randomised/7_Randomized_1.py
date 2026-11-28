# Example: QuickSort (Las Vegas Algorithm)

#  Randomized QuickSort Implementation

import random

def quicksort(arr):
    if len(arr) <= 1:
        return arr  # Base case

    pivot = random.choice(arr)  # Pick a random pivot
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quicksort(left) + middle + quicksort(right)  # Recursive sorting

# Example Usage
arr = [10, 7, 8, 9, 1, 5]
sorted_arr = quicksort(arr)
print("Sorted Array:", sorted_arr)
