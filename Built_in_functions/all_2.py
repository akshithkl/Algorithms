# instead of using all() function, we can also use a for loop to check if all elements in a list are zero.
count = [0, 0, 0]

for c in count:
    if c != 0:
        print(False)
        break
else:
    print(True)




def check_all_zero(count):
    for c in count:
        if c != 0:
            return False
    return True

count = [0, 1, 0]
print(check_all_zero(count))   # False