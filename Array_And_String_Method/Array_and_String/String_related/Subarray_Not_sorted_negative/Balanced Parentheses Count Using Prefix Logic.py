def longest_balanced_parentheses(s):
    prefix_sum = 0
    hashmap = {0: -1}
    max_length = 0

    for i in range(len(s)):
        if s[i] == '(':
            prefix_sum += 1
        else:
            prefix_sum -= 1

        if prefix_sum in hashmap:
            max_length = max(max_length, i - hashmap[prefix_sum])
        else:
            hashmap[prefix_sum] = i

    return max_length

# Example usage:
s = "(()())"    
print(longest_balanced_parentheses(s))  # Output: 6 (the longest balanced parentheses substring is "(()())")


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Sliding Window               |
# | **Array Type**       | String                       |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Two Pointers                 |
# | **Technique**        | Prefix Sum                   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
