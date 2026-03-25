# Using loop (DSA style)

s = "abc[def]"

for i in range(len(s)):
    if s[i] == "[":
        print("Found at index:", i)