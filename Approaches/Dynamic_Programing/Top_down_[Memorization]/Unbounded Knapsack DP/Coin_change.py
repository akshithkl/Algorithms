# Top-Down (Memoization)

def coinChange(coins, amount, memo={}):
    if amount in memo:
        return memo[amount]
    if amount == 0:
        return 0
    if amount < 0:
        return float('inf')  # Impossible case

    min_coins = float('inf')
    for coin in coins:
        res = coinChange(coins, amount - coin, memo)
        if res != float('inf'):
            min_coins = min(min_coins, res + 1)

    memo[amount] = min_coins
    return min_coins if min_coins != float('inf') else -1

print(coinChange([1, 2, 5], 11))  # Output: 3 (5+5+1)
