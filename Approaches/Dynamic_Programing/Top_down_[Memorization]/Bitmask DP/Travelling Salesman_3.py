def tsp_topdown(dist):
    n = len(dist)
    memo = {}  # dictionary memoization

    def dp(mask, pos):
        # Base case: all cities visited
        if mask == (1 << n) - 1:
            return dist[pos][0]  # return to start city

        # If result is already memoized
        if (mask, pos) in memo:
            return memo[(mask, pos)]

        ans = float('inf')

        # Try to go to every unvisited city
        for city in range(n):
            # Check if 'city' is not visited
            if not (mask & (1 << city)):  # (mask & (1 << city)) == 0 means unvisited
                new_mask = mask | (1 << city)  # mark 'city' as visited
                new_cost = dist[pos][city] + dp(new_mask, city)
                ans = min(ans, new_cost)

        memo[(mask, pos)] = ans
        return ans

    # Start from city 0 (mask = 1 means city 0 visited)
    return dp(1, 0)


# 🧠 Example
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

print("Minimum TSP cost:", tsp_topdown(dist))
