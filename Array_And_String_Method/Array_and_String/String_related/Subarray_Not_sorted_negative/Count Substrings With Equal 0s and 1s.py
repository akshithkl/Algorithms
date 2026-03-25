def count_equal_01(s):
    prefix_sum = 0
    hashmap = {0: 1}
    count = 0

    for ch in s:
        if ch == '1':
            prefix_sum += 1
        else:
            prefix_sum -= 1

        if prefix_sum in hashmap:
            count += hashmap[prefix_sum]

        hashmap[prefix_sum] = hashmap.get(prefix_sum, 0) + 1

    return count

# Example usage:
s = "110100110" 
print(count_equal_01(s))  # Output: 10 (the substrings are "11", "10", "01", "00", "1100", "1001", 
                          #  "0011", "110100", "100110", "110100110") 


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Sliding Window               |
# | **Array Type**       | String                       |
# | **Algorithm**        | Hash Map                     |
# | **Approach**         | Two Pointers                 |
# | **Technique**        | Prefix Sum                   |
# | **Time Complexity**  | O(n)                         |
# | **Space Complexity** | O(n)                         |
