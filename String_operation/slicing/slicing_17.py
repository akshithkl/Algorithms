s = ["abcd", "word", "make"]

res = []
for w in s:
    result = w[-1] + w[1:-1] + w[0]
    res.append(result)

print(res)
