a = "abcde"

for i in range(len(a)):
    w = a[i:] + a[:i]
    print(w)

print()

#  rotate the first k letter
k = 2
r = a[0:k]
rotate = r[::-1]

print(rotate + a[k:])