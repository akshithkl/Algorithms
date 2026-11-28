# This is the most important sliding window string problem.

def length_of_longest_substring(s):
    left = 0
    seen = set()
    max_length = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])
        max_length = max(max_length, right - left + 1)

    return max_length

s = "abcabcbb"
result = length_of_longest_substring(s)
print(result)  # Output: 3 (the longest substring without repeating characters is "abc")


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Sliding Window               |
# | **Array Type**       | String                       |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Two Pointers                 |
# | **Technique**        | Frequency Counting           |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(min(m,n)) where m is the number of unique characters in s |
