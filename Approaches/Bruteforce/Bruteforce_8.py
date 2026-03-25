import sys

def min_coins_brute_force(coins, amount):
    if amount == 0:
        return 0  # No coins needed for amount 0
    if amount < 0:
        return sys.maxsize  # Invalid case

    min_coins = sys.maxsize  # Initialize to a large number

    for coin in coins:
        result = min_coins_brute_force(coins, amount - coin)
        if result != sys.maxsize:
            min_coins = min(min_coins, result + 1)

    return min_coins

# Example Usage
coins = [1, 5, 10, 25]
amount = 37
min_count = min_coins_brute_force(coins, amount)
print(f"Minimum coins needed: {min_count}")
