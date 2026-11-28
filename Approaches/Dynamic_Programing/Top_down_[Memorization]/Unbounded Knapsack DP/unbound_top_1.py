def change_topdown(amount, coins):
    memo = {}
    
    def dfs(i, target):
        # Base cases
        if target == 0:
            return 1  # found a valid way
        if i == len(coins) or target < 0:
            return 0  # no way
        
        if (i, target) in memo:
            return memo[(i, target)]
        
        # Two choices: take coin[i] or skip it
        take = dfs(i, target - coins[i])  # use the same coin (unbounded)
        skip = dfs(i + 1, target)         # move to next coin
        
        memo[(i, target)] = take + skip
        return memo[(i, target)]
    
    return dfs(0, amount)

# Test
amount = 5
coins = [1, 2, 5]
print(change_topdown(amount, coins))  # Output: 4

# dp unbounded knapsack

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n · amount)     |
# | **Space Complexity** | O(n · amount)     |
