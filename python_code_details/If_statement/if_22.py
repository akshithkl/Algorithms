matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

for row in matrix:
    for val in row:
        if val % 2 == 0:
            print(val, "even")
        elif val % 3 == 0:
            print(val, "divisible by 3")
        else:
            print(val, "odd")
