def longest_k_distinct(s, k):
    left = 0
    count = {}
    max_length = 0

    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1

        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length

s = "eceba"
k = 2   
result = longest_k_distinct(s, k)
print(result)  # Output: 3 (the longest substring with at most 2 distinct characters is "ece")

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Sliding Window               |
# | **Array Type**       | String                       |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Two Pointers                 |
# | **Technique**        | Frequency Counting           |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(k) where k is the number of unique characters in s |
