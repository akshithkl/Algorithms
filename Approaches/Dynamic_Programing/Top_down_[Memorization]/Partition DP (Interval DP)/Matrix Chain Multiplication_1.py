def matrixChainOrder(p, i, j, dp):
    if i == j:
        return 0

    if dp[i][j] != -1:
        return dp[i][j]

    dp[i][j] = float('inf')
    for k in range(i, j):
        cost = (
            matrixChainOrder(p, i, k, dp)
            + matrixChainOrder(p, k + 1, j, dp)
            + p[i - 1] * p[k] * p[j]
        )
        dp[i][j] = min(dp[i][j], cost)

    return dp[i][j]

# Driver
p = [10, 20, 30, 40]
n = len(p)
dp = [[-1 for _ in range(n)] for _ in range(n)]

print("Minimum cost:", matrixChainOrder(p, 1, n - 1, dp))

# Output: Minimum cost: 18000

# | Metric           | Value    |
# | ---------------- | -------- |
# | Time Complexity  | O(n^3)   |
# | Space Complexity | O(n^2)   |

# Partition DP (Interval DP) Problem
# dp matrix chain multiplication dp
# matrix chain multiplication dp