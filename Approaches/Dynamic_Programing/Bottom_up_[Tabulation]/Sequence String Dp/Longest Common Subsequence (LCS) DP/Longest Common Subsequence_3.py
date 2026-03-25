class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)

        # dp[i][j] = LCS length of text1[:i], text2[:j]
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Fill from front to back
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[n][m]

text1 = "abcde"
text2 = "ace"
print(Solution().longestCommonSubsequence(text1, text2))  # Output: 3 ("ace")

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n * m)          |
# | **Space Complexity** | O(n * m)          |
# Longest Common Subsequence Problem
#  dp lcs dp
# algorithm dp bottom up tabulation
# approaches dynamic programming
#  technique dynamic programming
#  technique greedy
