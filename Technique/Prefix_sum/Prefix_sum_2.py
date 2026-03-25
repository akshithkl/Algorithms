# Optimized Approach using Prefix Sum (O(1) per query)

def compute_prefix_sum(arr):
    n = len(arr)
    prefix = [0] * n
    prefix[0] = arr[0]

    for i in range(1, n):
        prefix[i] = prefix[i - 1] + arr[i]

    return prefix

def range_sum(prefix, L, R):
    if L == 0:
        return prefix[R]
    return prefix[R] - prefix[L - 1]

# Input
arr = [2, 4, 6, 8, 10]
queries = [(1, 3), (0, 2), (2, 4)]

# Precompute prefix sum
prefix = compute_prefix_sum(arr)

# Answer queries
for L, R in queries:
    print(range_sum(prefix, L, R))  # Output: 18, 12, 24


# Preprocessing: O(n)

# Query Answering: O(1) per query
# ✅ Space Complexity: O(n) (for storing prefix sum)