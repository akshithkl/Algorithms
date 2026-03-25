# Brute Force String Search
# Time Complexity: O(n*m) - For each of the n-m+1 positions, comparing a substring of length m.
# Space Complexity: O(m) - Python slicing creates a temporary substring of length m.



def brute_force_search(text, pattern):
    n, m = len(text), len(pattern)
    for i in range(n - m + 1):  # Ensures we don't go out of bounds
        if text[i:i + m] == pattern:
            return i  # Found match
    return -1  # No match found


print(brute_force_search("englishlifecycle", "ycle"))  
