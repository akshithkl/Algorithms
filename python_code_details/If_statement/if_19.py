# break in OUTER loop (using flag)

stop = False

for i in range(1, 4):
    for j in range(1, 4):
        if i == 2 and j == 2:
            stop = True
            break
        print(i, j)
    if stop:
        break
