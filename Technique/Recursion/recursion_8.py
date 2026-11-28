

# Power of a number (a^b)

def power(a, b):
    if b == 0:
        return 1
    else:
        return a * power(a, b-1)

print(power(2, 3))  # Output: 8

# Time Complexity: O(b)
# Space Complexity: O(b)