
# Coin Change Problem (Greedy Approach)

def min_coins_greedy(coins, amount):
    coins.sort(reverse=True)  # Sort in descending order
    count = 0
    result = []

    for coin in coins:
        while amount >= coin:
            amount -= coin
            count += 1
            result.append(coin)

    return count, result

# Example Usage
coins = [1, 5, 10, 25]
amount = 37
min_count, used_coins = min_coins_greedy(coins, amount)
print(f"Minimum coins needed: {min_count}, Coins used: {used_coins}")


# | Metric              | Value            |
# |---------------------|------------------|
# | **Approach**        | Greedy           |
# | **Time Complexity** | `O(n + amount)`  |
# | **Space Complexity**| `O(amount)`      |
# | **Always Optimal?** | ❌ No            |