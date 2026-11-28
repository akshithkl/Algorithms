def is_safe(board, row, col, n):
    # Check the column
    for i in range(row):
        if board[i] == col:
            return False
    # Check diagonals
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i] == j:
            return False
    for i, j in zip(range(row, -1, -1), range(col, n)):
        if board[i] == j:
            return False
    return True

def solve_n_queens(board, row, n):
    if row == n:
        print(board)  # Print solution
        return
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col  # Place queen
            solve_n_queens(board, row + 1, n)  # Recur to place the next queen
            board[row] = -1  # Backtrack

def n_queens(n):
    board = [-1] * n
    solve_n_queens(board, 0, n)

n_queens(4)
