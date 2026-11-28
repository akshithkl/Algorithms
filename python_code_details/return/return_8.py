def find_first_even(lst):
    for num in lst:
        if num % 2 == 0:
            return num
    return -1  # if no even number found

print(find_first_even([1, 3, 5, 4]))  # Output: 4
print(find_first_even([1, 3, 5]))     # Output: -1


# 8. Using return inside loops