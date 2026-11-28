def check_inclusion(s1, s2):
    from collections import Counter

    need = Counter(s1)
    window = Counter()
    left = 0

    for right in range(len(s2)):
        window[s2[right]] += 1

        if right - left + 1 > len(s1):
            window[s2[left]] -= 1
            if window[s2[left]] == 0:
                del window[s2[left]]
            left += 1

        if window == need:
            return True

    return False

s1 = "abc"
s2 = "eidbaooo"
result = check_inclusion(s1, s2)
print(result)  # Output: True (s2 contains a permutation of s1, which is "ba")

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Sliding Window               |
# | **Array Type**       | String                       |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Two Pointers                 |
# | **Technique**        | Frequency Counting           |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(k) where k is the number of unique characters in s1 |
