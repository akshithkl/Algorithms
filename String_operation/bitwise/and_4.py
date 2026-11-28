a = "ab"
b = "bc"

print(set(a) & set(b))

c = "ef"
d = "lm"

print(set(c) & set(d))

# ❌ if list(new_arr[i]) & list(current): This is wrong because & (intersection) does NOT work on lists in Python.