def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True

s = "A man, a plan, a canal: Panama"
s = ''.join(filter(str.isalnum, s)).lower() 
print(is_palindrome(s))  # Output: True


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Check if a string is palindrome |
# | **Array Type**       | Not sorted, can have special characters |
# | **Algorithm**        | Two-pointer approach |
# | **Approach**         | Use two pointers from start and end of string |
# | **Technique**        | Two-pointer approach |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |