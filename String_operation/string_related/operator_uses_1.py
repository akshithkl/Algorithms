arr = ['abc','efg','dat', 'abc']

res = ''

for c in arr:
    if set(res) & set(c):
        continue
    res += c
print(res)


toatl = ''
for c in arr:
    if set(toatl) in set(c):
        continue
    toatl += c
print(toatl)


val = "abc"
word = "abcde"

if set(val) in set():
    print("val is in word")
else:    
    print("val is not in word")

if set(val) <= set(word):
    print("val is a subset of word")
else:
    print("val is not a subset of word")

if set(val) & set(word):
    print("val and word have common characters")
else:
    print("val and word do not have common characters")

    