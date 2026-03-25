# Find two characters whose ASCII sum = target


def pair_in_sorted_string(s, target):
    left = 0
    right = len(s) - 1

    while left < right:
        current_sum = ord(s[left]) + ord(s[right])

        if current_sum == target:
            return (s[left], s[right])
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return None

s = "abcde"
target = ord('a') + ord('e')
result = pair_in_sorted_string(s, target)


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Find a pair of characters in a sorted string whose ASCII sum equals a target |
# | **Array Type**       | Sorted string |
# | **Algorithm**        | Two-pointer approach |
# | **Approach**         | Use two pointers from start and end of string |
# | **Technique**        | Two-pointer approach |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(1)                         |