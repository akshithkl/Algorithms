class Solution:
    def matrixChainMultiplication(self, p):
        n = len(p)
        memo = {}

        def dfs(i, j):
            # Base case: only one matrix
            if i == j:
                return 0

            # Check memoized result
            if (i, j) in memo:
                return memo[(i, j)]

            best = float('inf')

            # Try every possible split point
            for k in range(i, j):
                cost = (
                    dfs(i, k)
                    + dfs(k + 1, j)
                    + p[i - 1] * p[k] * p[j]
                )
                best = min(best, cost)

            memo[(i, j)] = best
            return best

        # multiply from matrix 1 to matrix n-1
        return dfs(1, n - 1)


# Example
p = [10, 20, 30, 40]
print(Solution().matrixChainMultiplication(p))  # Output → 18000


# | Metric           | Value    |
# | ---------------- | -------- |
# | Time Complexity  | O(n^3)   |
# | Space Complexity | O(n^2)   |

# Partition DP (Interval DP) Problem
# dp matrix chain multiplication dp
# matrix chain multiplication dp