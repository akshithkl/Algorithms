#  Deeply Nested Example (data.value.val)

class Inner:
    def __init__(self, val):
        self.val = val

class Mid:
    def __init__(self, value):
        self.value = value

class Outer:
    def __init__(self, data):
        self.data = data

# Create nested objects
inner = Inner(42)
mid = Mid(inner)
outer = Outer(mid)

# Access nested value
print(outer.data.value.val)  # Output: 42
