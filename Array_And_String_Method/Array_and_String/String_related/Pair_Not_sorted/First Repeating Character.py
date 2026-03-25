def first_repeating_char(s):
    seen = set()

    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)

    return None

s = "hello"
result = first_repeating_char(s)
print(result)  # Output: 'l'

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | First Repeating Character Detection |
# | **Array Type**       | Unsorted String              |
# | **Algorithm**        | HashMap (like Two Sum)       |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Character Frequency Mapping  |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
