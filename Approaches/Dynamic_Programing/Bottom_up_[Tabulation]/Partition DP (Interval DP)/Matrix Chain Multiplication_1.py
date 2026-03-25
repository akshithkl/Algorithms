def matrixChainOrder(p):
    n = len(p)
    dp = [[0] * n for _ in range(n)]

    for length in range(2, n):  # chain length
        for i in range(1, n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j]
                dp[i][j] = min(dp[i][j], cost)

    return dp[1][n - 1]

p = [10, 20, 30, 40]
print("Minimum cost:", matrixChainOrder(p))

# Output: Minimum cost: 18000
# | Metric           | Value    |
# | ---------------- | -------- |
# | Time Complexity  | O(n^3)   |
# | Space Complexity | O(n^2)   |

# Partition DP (Interval DP) Problem
# dp matrix chain multiplication dp
# matrix chain multiplication dp