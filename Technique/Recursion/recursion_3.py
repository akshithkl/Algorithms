# Find the nth number in an array recursively

def find_element(arr, index, current=0):
    if current == index:
        return arr[current]
    else:
        return find_element(arr, index, current + 1)

arr = [10, 20, 30, 40, 50]
print(find_element(arr, 3))  # Output: 40



# Time Complexity: O(n)

# Space Complexity: O(n)