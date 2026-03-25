# Build Number from String
num_str = "12345"
cur = 0

for ch in num_str:
    cur = cur * 10 + int(ch)

print(cur)