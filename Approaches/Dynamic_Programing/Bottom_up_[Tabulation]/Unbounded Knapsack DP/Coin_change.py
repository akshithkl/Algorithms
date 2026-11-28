# Bottom-Up (Tabulation)

def coinChange(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for coin in coins:
            if a - coin >= 0:
                dp[a] = min(dp[a], dp[a - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1

print(coinChange([1, 2, 5], 11))  # Output: 3 (5+5+1)


# | Aspect               | Complexity    |
# | -------------------- | ------------- |
# | **Time Complexity**  | O(n · amount) |
# | **Space Complexity** | O(amount)     |
