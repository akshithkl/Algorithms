# Check Overflow While Building Number

INT_MAX = 2**31 - 1
num_str = "2147483648"

cur = 0

for ch in num_str:
    digit = int(ch)

    if cur > INT_MAX // 10 or \
       (cur == INT_MAX // 10 and digit > 7):
        print("Overflow")
        break

    cur = cur * 10 + digit

else:
    print("No Overflow:", cur)