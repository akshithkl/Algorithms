def compare_second_element(x):
    return x[1]

arr = [("apple", 5), ("banana", 2), ("cherry", 7)]

# Use the key function
arr.sort(key=compare_second_element)

print(arr)  # Output: [('banana', 2), ('apple', 5), ('cherry', 7)]
