# Circular array index
arr = [10, 20, 30, 40]
index = (7) % len(arr)     # 7 % 4 = 3
print(arr[index])          # 40

# 24-hour clock
hour = (22 + 5) % 24       # 3 AM
print(hour)                # 3
