a = 'bca'
s_a =  sorted(a)
print (s_a)

v = (1, 3, 2)
s_v = sorted(v)
print(s_v)
print(tuple(s_v))

g = {30: 'three', 10: 'one', 20: 'two'}
s_g = sorted(g)
print(s_g)
# print(dict(s_g))

p = {30: 'three', 100: 'one', 20: 'two', 20: 'one', 20: 'three'}
s_p_d = sorted(p.items())
print(s_p_d)
# ❌ You cannot have multiple 20 keys.
# last value wins

print(dict(s_p_d))




p = {}

p[20] = ['two', 'one', 'three']

print(p)