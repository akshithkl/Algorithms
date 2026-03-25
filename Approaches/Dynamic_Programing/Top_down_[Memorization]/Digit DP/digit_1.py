# Given two integers N and S, count how many non-negative integers less than or equal to N have a sum of digits exactly equal to S

def countNumbersWithSumTopDown(N: int, S: int) -> int:
    digits = list(map(int, str(N)))
    n = len(digits)
    memo = {}

    def dp(pos, tight, current_sum):
        # Base case: all digits processed
        if pos == n:
            return 1 if current_sum == S else 0

        key = (pos, tight, current_sum)
        if key in memo:
            return memo[key]

        limit = digits[pos] if tight else 9
        ans = 0
        for d in range(0, limit + 1):
            ans += dp(pos + 1, tight and d == limit, current_sum + d)

        memo[key] = ans
        return ans

    return dp(0, True, 0)


# Example
N = 100
S = 5
print("Top-Down:", countNumbersWithSumTopDown(N, S))



# | Aspect              | Details                                                         |
# | ------------------- | --------------------------------------------------------------- |
# | Algorithm Technique | Digit DP (DP on digits)                                         |
# | States              | `(pos, tight, current_sum)`                                     |
# | Recurrence          | Try all digits from 0 to `limit` (tight constraint)             |
# | Time Complexity     | `O(n * S)`                                                      |
# | Space Complexity    | `O(n * S)`                                                      |
# | Key Idea            | Count valid numbers **digit by digit** using memoized recursion |
