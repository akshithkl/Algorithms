# Count Digits

n = 975785468
count = 0

while n > 0:
    n = n // 10
    count += 1

print(count)