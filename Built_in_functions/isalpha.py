c = "a"

if c.isalpha():
    print("It is a character")
else:
    print("Not a character")


# | Character | isalpha() | isdigit() | isalnum() | Single char? |
# | --------- | --------- | --------- | --------- | ------------ |
# | `"a"`     | ✅         | ❌         | ✅         | ✅            |
# | `"7"`     | ❌         | ✅         | ✅         | ✅            |
# | `"["`     | ❌         | ❌         | ❌         | ✅            |
# | `"abc"`   | ✅         | ❌         | ✅         | ❌            |
