def tsp_topdown(dist):
    n = len(dist)
    # DP memo: dp[mask][pos] = min cost to visit cities in 'mask' ending at city 'pos'
    memo = [[-1 for _ in range(n)] for _ in range(2 ** n)]

    def dp(mask, pos):
        # Base case: all cities visited
        if mask == (2 ** n) - 1:
            return dist[pos][0]  # go back to start city (0)

        # Return cached result if already computed
        if memo[mask][pos] != -1:
            return memo[mask][pos]

        ans = float('inf')

        # Try to go to every unvisited city
        for city in range(n):
            # Check if 'city' is not visited
            if (mask // (2 ** city)) % 2 == 0:
                new_mask = mask + (2 ** city)  # mark 'city' as visited
                new_cost = dist[pos][city] + dp(new_mask, city)
                ans = min(ans, new_cost)

        memo[mask][pos] = ans
        return ans

    # Start from city 0, with only city 0 visited
    return dp(1, 0)


# 🧠 Example distance matrix
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

print("Minimum TSP cost:", tsp_topdown(dist))

# Travelling Salesman Problem using Top-down Dynamic Programming with Bitmasking
# Time Complexity: O(n^2 * 2^n)
# Space Complexity: O(n * 2^n)
