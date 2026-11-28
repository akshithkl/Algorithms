# Check if a Number is Even or Odd (Using AND &)

def is_even(n):
    return (n & 1) == 0  # If LSB is 0, it's even; otherwise, odd

print(is_even(4))  # Output: True (Even)
print(is_even(7))  # Output: False (Odd)


# Time Complexity: O(1)