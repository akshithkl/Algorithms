def knapsack_01_topdown(weights, values, capacity):
    n = len(weights)
    memo = {}

    def dfs(i, remaining_w):
        # Base case: no items left or capacity 0
        if i == n or remaining_w == 0:
            return 0
        
        if (i, remaining_w) in memo:
            return memo[(i, remaining_w)]
        
        # Option 1: skip current item
        skip = dfs(i + 1, remaining_w)
        
        # Option 2: take current item (if it fits)
        take = 0
        if weights[i] <= remaining_w:
            take = values[i] + dfs(i + 1, remaining_w - weights[i])
        
        memo[(i, remaining_w)] = max(skip, take)
        return memo[(i, remaining_w)]
    
    return dfs(0, capacity)

# Test
weights = [2, 3, 4, 5]
values = [3, 4, 5, 8]
capacity = 5
print(knapsack_01_topdown(weights, values, capacity))  # Output: 8

#  01 knapsack
# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# |Algorithm           | Dynamic Programming |
# |Approach           | Top-Down (Memorization) |
# |Technique          | Recursive         |
# | **Time Complexity**  | O(n · capacity)   |
# | **Space Complexity** | O(n · capacity)   |



#                        (0,5)
#                     /           \
#             skip(1)               take(0)
#             (1,5)                 (1,3)
#          /       \               /       \
#   skip(2)         take(1)    skip(2)    take(1)
#    (2,5)           (2,2)      (2,3)      (2,0)
#   /     \         /     \     /    \      /   \
# skip(3) take(2) skip(3) take(2) skip(3) take(2) skip(3) take(2)
# (3,5)  (3,1)   (3,2)  (3,-2)(3,3) (3,-1)(3,0) (3,-3)
#  / \     / \    ...     ...   ...    ...    ...   ...


