arr = [("apple", 5), ("banana", 2), ("cherry", 7)]

# Sort by the second element in each tuple (value)
arr.sort(key=lambda x: x[1])
print(arr)  # [('banana', 2), ('apple', 5), ('cherry', 7)]








#  What is a Custom Comparator in Sorting?
# A custom comparator is a user-defined function or logic that tells the sorting algorithm how to compare two elements. 
# Instead of relying on default comparison (<, >, etc.), a custom comparator gives you control over the order of sorting
# (ascending, descending, by length, by frequency, etc.).


#  Why use a Custom Comparator?
# To sort complex data types (like pairs, tuples, or objects)

# To sort based on specific fields

# To sort in descending or custom-defined order

# To implement multi-level sorting (e.g., sort by age, then by name)

