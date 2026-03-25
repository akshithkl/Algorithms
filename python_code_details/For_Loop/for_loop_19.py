# simple 3x3 grid
m = 3   # rows
n = 3   # columns

# choose a position
i = 1
j = 1
k = 1

print("Cells around (i,j):\n")

for r in range(max(0, i-k), min(m, i+k+1)):
    for c in range(max(0, j-k), min(n, j+k+1)):
        print(r, c)