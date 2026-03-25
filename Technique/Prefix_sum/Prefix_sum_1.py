# Brute Force Approach (O(n) per query)
def range_sum_brute_force(arr, L, R):
    return sum(arr[L:R+1])  # Sums elements from index L to R

arr = [2, 4, 6, 8, 10]
queries = [(1, 3), (0, 2), (2, 4)]

for L, R in queries:
    print(range_sum_brute_force(arr, L, R))  # Output: 18, 12, 24

# Correct Answer, but ❌ Time Complexity = O(n) per query