def tsp_bottomup(dist):
    n = len(dist)
    INF = float('inf')

    # dp[mask][pos] = min cost to visit cities in 'mask' ending at city 'pos'
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0  # starting at city 0, only city 0 visited

    # Iterate over all masks
    for mask in range(1, 1 << n):
        for u in range(n):
            # If city u is in this mask
            if mask & (1 << u):
                for v in range(n):
                    # if city v is not visited in mask
                    if not (mask & (1 << v)):
                        new_mask = mask | (1 << v)
                        dp[new_mask][v] = min(dp[new_mask][v], dp[mask][u] + dist[u][v])

    # Return minimum cost to visit all cities and return to start
    full_mask = (1 << n) - 1
    return min(dp[full_mask][i] + dist[i][0] for i in range(1, n))


# 🧠 Example distance matrix
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

print("Minimum TSP cost (Bottom-Up):", tsp_bottomup(dist))
