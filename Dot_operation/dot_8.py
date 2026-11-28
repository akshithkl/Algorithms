#  JSON-style Dictionary with Dot-like Access (using a class)

class DotDict:
    def __init__(self, d):
        for k, v in d.items():
            setattr(self, k, v)

data = DotDict({"user": DotDict({"profile": DotDict({"name": "Alice","age": 25 })})})

print(data.user.profile.name)  # Alice
print(data.user.profile.age)   # 25
