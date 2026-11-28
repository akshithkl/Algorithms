
#This solution checks all possible pairs in the array.

# Brute Force Pair Sum
# Time Complexity: O(n^2) - Two nested loops each iterating over the array.
# Space Complexity: O(n^2) in the worst case (if every pair sums to target, the output list stores ~n(n-1)/2 pairs).


def brute_force_pair_sum(nums, target):
    pairs = []
    n = len(nums)

    # Try all possible pairs (i, j)
    for i in range(n):
        for j in range(i + 1, n):  # Avoid duplicate pairs
            if nums[i] + nums[j] == target:
                pairs.append((nums[i], nums[j]))

    return pairs

# Example Usage
nums = [1, 4, 6, 8, 3, 7]
target = 10
print("Pairs that sum to", target, ":", brute_force_pair_sum(nums, target))

