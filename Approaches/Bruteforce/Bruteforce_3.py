# Brute Force String Matching
# Time Complexity: O(n*m) - For each starting index in the text (n-m+1 possibilities),
#                  we may compare up to m characters.
# Space Complexity: O(1) - Only constant extra space is used.
def brute_force_string_match(text, pattern):
    n, m = len(text), len(pattern)
    
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        if j == m:
            print(f"Pattern found at index {i}")

# Example usage
text = "abcdabcabc"
pattern = "abc"
brute_force_string_match(text, pattern)
