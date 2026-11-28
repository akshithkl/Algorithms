def count_paths(i, n):
    if i == n:
        return 1  # found a valid path
    if i > n:
        return 0  # invalid path
    return count_paths(i + 1, n) + count_paths(i + 2, n)

print(count_paths(0, 3))  # Output: 3


# 5. Recursive Function with return 1 and return 0