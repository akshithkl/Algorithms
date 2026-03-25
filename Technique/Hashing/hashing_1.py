def find_duplicates(arr):
    seen = set()
    duplicates = set()

    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)

arr = [1, 2, 3, 1, 2, 4, 5]
print(find_duplicates(arr))  # Output: [1, 2]
