# Traveling Salesman Problem (TSP) Using a Heuristic Approach

#  Heuristic Solution (O(N²))

import numpy as np

def nearest_neighbor_tsp(distance_matrix, start=0):
    n = len(distance_matrix)
    visited = [False] * n
    path = [start]  # Start from the given city
    visited[start] = True
    total_distance = 0

    for _ in range(n - 1):
        last = path[-1]
        nearest_city = -1
        min_distance = float('inf')

        for city in range(n):
            if not visited[city] and 0 < distance_matrix[last][city] < min_distance:
                nearest_city = city
                min_distance = distance_matrix[last][city]

        path.append(nearest_city)
        visited[nearest_city] = True
        total_distance += min_distance

    total_distance += distance_matrix[path[-1]][start]  # Return to start
    path.append(start)
    
    return path, total_distance

# Example Usage
distance_matrix = np.array([
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
])

path, distance = nearest_neighbor_tsp(distance_matrix)
print("Approximate TSP Path:", path)
print("Total Distance:", distance)
