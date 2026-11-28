# Check If Two Strings Are Anagrams (Pair Frequency Logic)

def is_anagram(s, t):
    if len(s) != len(t):
        return False

    count = {}

    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for ch in t:
        if ch not in count:
            return False
        count[ch] -= 1
        if count[ch] < 0:
            return False

    return True

s = "listen"
t = "silent"
print(is_anagram(s, t))  # Output: True

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Two String Anagram Detection |
# | **Array Type**       | Unsorted Strings             |
# | **Algorithm**        | HashMap (like Two Sum)       |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Character Frequency Mapping  |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
