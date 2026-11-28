def outer(x):
    def inner(y):
        return y * 2
    return inner(x)

print(outer(5))  # Output: 10

# 7. Return in Nested Functions