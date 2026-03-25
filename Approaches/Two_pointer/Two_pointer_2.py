def remove_duplicates(arr):
    if not arr:
        return 0

    i = 0  # Pointer for the position of unique elements
    for j in range(1, len(arr)):
        if arr[j] != arr[i]:  # Found a new unique element
            i += 1
            arr[i] = arr[j]

    return i + 1,  arr # Number of unique elements

# Example Usage
arr = [1, 1, 2, 2, 3, 4, 4, 5]
print(remove_duplicates(arr))  # Output: 5 (Unique elements: [1, 2, 3, 4, 5])


# 🔹 Definition: Uses two pointers to traverse a data structure efficiently, either from opposite ends or in the same direction.
# 🔹 Best For: Searching, merging, and optimization problems.
# 🔹 Time Complexity: Usually O(N) (better than brute force O(N²)).