a = 22
b = 7

print(a / b)  # Regular division (float result)
print(a // b) # Floor division (integer result)
print(int(a / b)) # Truncated division (integer result)

print()

a = -22
b = 7

print(a / b)  # output: -3.142857142857143
print(a // b) # output: -4 (floor division rounds down to the nearest integer)
print(int(a / b)) # output: -3 (truncated division truncates the decimal part)