def tsp_bottom_up(dist):
    n = len(dist)
    dp = [[float('inf')] * n for _ in range(1 << n)]
    dp[1][0] = 0  # start at city 0

    for mask in range(1 << n):
        for u in range(n):
            if dp[mask][u] == float('inf'):
                continue
            for v in range(n):
                if mask & (1 << v):  # if already visited
                    continue
                next_mask = mask | (1 << v)
                dp[next_mask][v] = min(dp[next_mask][v], dp[mask][u] + dist[u][v])

    # return to start
    full_mask = (1 << n) - 1
    ans = float('inf')
    for i in range(n):
        ans = min(ans, dp[full_mask][i] + dist[i][0])
    return ans

dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

# Example usage
print(tsp_bottom_up(dist))

# | Metric           | Value          |
# | ---------------- | -------------- |
# | Time Complexity  | O(n^2 * 2^n)   |
# | Space Complexity | O(n * 2^n)     |

# Travelling Salesman Problem using Bottom-Up DP with Bitmasking
# tsp bottom up bitmask dp
