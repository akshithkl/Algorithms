class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)
        memo = {}

        def dfs(i, j):
            # Base case: if one string is fully traversed
            if i == n or j == m:
                return 0

            # Already computed
            if (i, j) in memo:
                return memo[(i, j)]

            if text1[i] == text2[j]:
                # Match: take 1 + next
                memo[(i, j)] = 1 + dfs(i + 1, j + 1)
            else:
                # No match: skip one char either in text1 or text2
                memo[(i, j)] = max(dfs(i + 1, j), dfs(i, j + 1))

            return memo[(i, j)]

        return dfs(0, 0)

text1 = "abcde"
text2 = "ace"
print(Solution().longestCommonSubsequence(text1, text2))  # Output: 3 ("ace")

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n * m)          |
# | **Space Complexity** | O(n * m)          |
# Longest Common Subsequence Problem
#  dp lcs dp
# algorithm dp top down memorization
# approaches dynamic programming
#  technique dynamic programming
#  technique greedy
#  technique depth first search

