def has_duplicate(s):
    seen = set()

    for ch in s:
        if ch in seen:
            return True
        seen.add(ch)

    return False

s = "hello"
print(has_duplicate(s))  # Output: True


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Duplicate Character Detection|
# | **Array Type**       | Unsorted String              |
# | **Algorithm**        | HashMap (like Two Sum)       |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Character Frequency Mapping  |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
