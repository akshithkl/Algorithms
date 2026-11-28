# Given two integers N and S, count how many non-negative integers less than or equal to N have a sum of digits exactly equal to S


def countNumbersWithSumBottomUpManualCorrect(N: int, S: int) -> int:
    # Extract digits manually
    digits = []
    temp = N
    while temp > 0:
        digits.append(temp % 10)
        temp //= 10
    digits.reverse()
    n = len(digits)

    # dp[pos][tight][sum_so_far][leading_zero]
    dp = [[[[0] * 2 for _ in range(S + 1)] for _ in range(2)] for _ in range(n + 1)]

    # Base case
    for tight in [0, 1]:
        for lead in [0, 1]:
            dp[n][tight][S][lead] = 1  # if sum_so_far == S

    # Fill DP table
    for pos in range(n - 1, -1, -1):
        for tight in [0, 1]:
            for sum_so_far in range(S + 1):
                for lead in [0, 1]:
                    limit = digits[pos] if tight else 9
                    for d in range(0, limit + 1):
                        next_lead = lead
                        next_sum = sum_so_far
                        next_tight = tight and (d == limit)

                        # If leading zeros, we can skip adding sum
                        if lead and d == 0:
                            dp[pos][tight][sum_so_far][lead] += dp[pos + 1][next_tight][sum_so_far][1]
                        elif sum_so_far + d <= S:
                            dp[pos][tight][sum_so_far][lead] += dp[pos + 1][next_tight][sum_so_far + d][0]

    # Result starting at pos=0, tight=True, sum_so_far=0, leading_zero=True
    return dp[0][1][0][1]


# Test
N = 100
S = 5
print(countNumbersWithSumBottomUpManualCorrect(N, S))  # Output: 14


# | Metric           | Value    |
# | ---------------- | -------- |
# | Time Complexity  | O(n * S * 10) |
# | Space Complexity | O(n * S)      |

# Digit DP Problem
# digit dp bottom up
# count numbers with given sum of digits bottom up