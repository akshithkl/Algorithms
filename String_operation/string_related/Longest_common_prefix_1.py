def longest_common_prefix(strs):
    if not strs:
        return ""
    
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]  # Reduce prefix
            if not prefix:
                return ""
    return prefix

# Example
print(longest_common_prefix(["flower", "flow", "flight"]))  # Output: "fl"
