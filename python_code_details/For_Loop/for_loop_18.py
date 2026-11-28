# Matrix example
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

m = len(matrix)        # number of rows
n = len(matrix[0])     # number of columns

# center position
i = 0   # row index
j = 0   # column index
k = 1   # distance

print("Matrix:")
for row in matrix:
    print(row)

print("\nCenter position:", (i, j))
print("k =", k)

print("\nCells visited:\n")

# MAIN LOGIC (your code)
for r in range(max(0, i-k), min(m, i+k+1)):
    for c in range(max(0, j-k), min(n, j+k+1)):
        print(f"Position ({r},{c}) -> Value =", matrix[r][c])