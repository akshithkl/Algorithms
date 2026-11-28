def tsp_top_down(dist):
    n = len(dist)
    memo = [[-1] * n for _ in range(1 << n)]

    def dp(mask, pos):
        # Base case: all cities visited → return to start (0)
        if mask == (1 << n) - 1:
            return dist[pos][0]

        if memo[mask][pos] != -1:
            return memo[mask][pos]

        ans = float('inf')
        for city in range(n):
            if not (mask & (1 << city)):  # if city not visited
                new_cost = dist[pos][city] + dp(mask | (1 << city), city)
                ans = min(ans, new_cost)

        memo[mask][pos] = ans
        return ans

    return dp(1, 0)  # start from city 0, mask=000...001


# Example usage
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
print(tsp_top_down(dist))
 

# | Metric           | Value          |
# | ---------------- | -------------- |
# | Time Complexity  | O(n^2 * 2^n)   |
# | Space Complexity | O(n * 2^n)     |

# Travelling Salesman Problem using Top-Down DP with Bitmasking
# tsp top down bitmask dp
