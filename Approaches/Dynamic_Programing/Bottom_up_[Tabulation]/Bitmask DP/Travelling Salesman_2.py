def tsp_simple(dist, visited, pos):
    n = len(dist)
    if all(visited):
        return dist[pos][0]

    ans = float('inf')
    for city in range(n):
        if not visited[city]:
            visited[city] = True
            ans = min(ans, dist[pos][city] + tsp_simple(dist, visited, city))
            visited[city] = False
    return ans

dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
print(tsp_simple(dist, [True] + [False]*3, 0))

# Travelling Salesman Problem using Simple Recursion
# Time Complexity: O(n!)
# Space Complexity: O(n) for recursion stack
