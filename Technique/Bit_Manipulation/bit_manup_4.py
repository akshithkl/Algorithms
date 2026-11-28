#  Find the Only Non-Repeating Element in an Array

def find_unique(arr):
    unique = 0
    for num in arr:
        unique ^= num  # XOR all elements
    return unique

print(find_unique([4, 3, 2, 4, 2, 3, 7]))  # Output: 7

#  Time Complexity: O(N)