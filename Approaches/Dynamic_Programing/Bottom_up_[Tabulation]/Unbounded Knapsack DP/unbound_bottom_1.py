# Bottom-up DP approach to Coin Change II
def change(amount, coins):
    # dp[i] will store number of ways to make amount i
    dp = [0] * (amount + 1)
    dp[0] = 1  # base case: 1 way to make amount 0 (use no coins)
    
    # iterate over each coin
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] += dp[x - coin]
    
    return dp[amount]

# Test
amount = 5
coins = [1, 2, 5]
print(change(amount, coins))  # Output: 4

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n · amount)     |
# | **Space Complexity** | O(amount)         |

# Unbounded Knapsack Problem