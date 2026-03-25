# 🟢 Ultra Simple Example  

d = {"a": 10}

print(d.get("a"))    # 10
print(d.get("b"))    # None
print(d.get("b", 0)) # 0
print(d.get("a", 0)) # 10
print(d.get("c", "Not Found")) # Not Found
print(d.get("a", "Not Found")) # 10
print(d.get("d", 5)) # 5
