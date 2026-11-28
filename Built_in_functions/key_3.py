a = [[2, 3], [1, 3], [4, 1], [1, 5]]
print(a)

v = sorted(a, key=lambda x: x[0])
print(v)

w = sorted(a, key=lambda x: x[1])
print(w)

b = sorted(a, key=lambda x: (x[1], x[0])) # it sort both x[0] and x[1]
print(b)