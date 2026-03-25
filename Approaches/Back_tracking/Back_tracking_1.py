
# Backtracking Code for N-Queens

def is_safe(board, row, col, n):
    # Check the column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i, j = row, col
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True

def solve_nqueens(board, row, n):
    if row == n:  # Base case: All queens are placed
        for row in board:
            print(" ".join("Q" if x else "." for x in row))
        print("\n")
        return

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1  # Place queen
            solve_nqueens(board, row + 1, n)  # Recur to next row
            board[row][col] = 0  # Backtrack (remove queen)

def n_queens(n):
    board = [[0] * n for _ in range(n)]
    solve_nqueens(board, 0, n)

# Example usage:
n = 4
n_queens(n)
