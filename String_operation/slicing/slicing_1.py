s = "MCMXCIV"

print(f's[:]      -> "{s[:]}"')          # Full string: "MCMXCIV"
print(f's[0:]     -> "{s[0:]}"')         # From index 0 to end: "MCMXCIV"
print(f's[:0]     -> "{s[:0]}"')         # Up to index 0 (not including 0): "" (empty)

print(f's[1:]     -> "{s[1:]}"')         # From index 1 to end: "CMXCIV"
print(f's[:1]     -> "{s[:1]}"')         # Up to index 1: "M"
print(f's[2:5]    -> "{s[2:2+3]}"')      # From index 2 to 5: "MXC"
print(f's[0:1]    -> "{s[0:1]}"')        # From 0 to 1: "M"
print(f's[1:1]    -> "{s[1:1]}"')        # From 1 to 1 (empty): ""

print(f's[:-1]    -> "{s[:-1]}"')        # Everything except the last char: "MCMXCI"
print(f's[-1]     -> "{s[-1]}"')         # Last character: "V"


# s[:]      -> "MCMXCIV"
# s[0:]     -> "MCMXCIV"
# s[:0]     -> ""
# s[1:]     -> "CMXCIV"
# s[:1]     -> "M"
# s[2:5]    -> "MXC"
# s[0:1]    -> "M"
# s[1:1]    -> ""
# s[:-1]    -> "MCMXCI"
# s[-1]     -> "V"