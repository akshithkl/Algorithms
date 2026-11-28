INT_MAX = 2**31 - 1

cur_num = 0
for num in "975785468":
    digit = int(num)

    if cur_num > INT_MAX // 10 or \
       (cur_num == INT_MAX // 10 and digit > INT_MAX % 10):
        print("Overflow")
        break

    cur_num = cur_num * 10 + digit

print(cur_num)