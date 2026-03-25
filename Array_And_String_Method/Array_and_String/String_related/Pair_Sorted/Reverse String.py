# Reverse String (In-place)

def reverse_string(s):
    s = list(s)
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1

    return "".join(s)

s = "Hello, World!"
reversed_s = reverse_string(s)
print(reversed_s)  # Output: !dlroW ,olleH


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Reverse a string in-place |
# | **Array Type**       | String |
# | **Algorithm**        | Two-pointer approach |
# | **Approach**         | Use two pointers from start and end of string |
# | **Technique**        | Two-pointer approach |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |