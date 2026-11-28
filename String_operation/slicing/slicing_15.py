s = "ABCDE"
res = []

for i in range(len(s)):
    for j in range(i, len(s)):
        res.append(s[i:j+1])

print(res)

# like Brute force

# A
# AB
# ABC
# ABCD
# ABCDE
# 
# B
# BC
# BCD
# BCDE
# ...................

