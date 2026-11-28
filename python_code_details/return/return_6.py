def get_stats(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return total, average

t, a = get_stats([10, 20, 30])
print("Total:", t)      # Output: Total: 60
print("Average:", a)    # Output: Average: 20.0


# 6. Return Multiple Values