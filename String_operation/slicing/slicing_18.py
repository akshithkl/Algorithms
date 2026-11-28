a = 1234
astr = str(a)
for i in range(len(astr)):
    w = astr[i:] + astr[:i]
    print(int(w))