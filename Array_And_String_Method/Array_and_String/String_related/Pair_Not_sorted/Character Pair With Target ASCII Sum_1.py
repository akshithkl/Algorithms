# Unsorted string → Use HashMap (like Two Sum)

def pair_with_ascii_sum(s, target):
    seen = set()

    for ch in s:
        need = target - ord(ch)

        for prev in seen:
            if ord(prev) == need:
                return (prev, ch)

        seen.add(ch)

    return None

s = "hello"
target = ord('h') + ord('o')
result = pair_with_ascii_sum(s, target)
print(result)  # Output: ('h', 'o')

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Two Sum (Character Pair)     |
# | **Array Type**       | Unsorted String              |
# | **Algorithm**        | HashMap (like Two Sum)       |
# | **Approach**         | Single Pass                  |
# | **Technique**        | Character ASCII Value Mapping|
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
