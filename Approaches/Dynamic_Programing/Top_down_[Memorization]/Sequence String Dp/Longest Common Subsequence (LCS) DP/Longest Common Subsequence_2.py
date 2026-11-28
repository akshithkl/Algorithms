def lcs(s1, s2, i=0, j=0, memo={}):
    if (i, j) in memo:
        return memo[(i, j)]
    if i >= len(s1) or j >= len(s2):
        return 0

    if s1[i] == s2[j]:
        memo[(i, j)] = 1 + lcs(s1, s2, i+1, j+1, memo)
    else:
        memo[(i, j)] = max(lcs(s1, s2, i+1, j, memo), lcs(s1, s2, i, j+1, memo))

    return memo[(i, j)]

print(lcs("abcde", "ace"))  # Output: 3 ("ace")

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n * m)          |
# | **Space Complexity** | O(n * m)          |
# Longest Common Subsequence Problem
#  dp lcs dp
# algorithm dp top down memorization