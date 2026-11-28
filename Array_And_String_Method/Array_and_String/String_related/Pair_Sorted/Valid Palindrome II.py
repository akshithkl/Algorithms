# Valid Palindrome II (Delete One Character)

def valid_palindrome(s):
    def check(l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return check(left + 1, right) or check(left, right - 1)
        left += 1
        right -= 1

    return True

s = "abca"
print(valid_palindrome(s))  # Output: True


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Valid Palindrome II (Delete One Character) |
# | **Array Type**       | String |
# | **Algorithm**        | Two-pointer approach |
# | **Approach**         | Use two pointers from start and end of string, and if mismatch occurs, try skipping either left or right character |
# | **Technique**        | Two-pointer approach with recursion |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |