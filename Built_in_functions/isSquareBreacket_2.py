s = "abc[def]"

index = s.find("[")

if index != -1:
    print("Found at index:", index)
else:
    print("Not found")