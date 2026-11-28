s = "ABCD"
n = len(s)

for i in range(n // 2):
    left = s[:i]
    middle = s[i + 1:n - i - 1]
    right = s[n - i:]

    result = s[n - i - 1] + right + middle + left + s[i]
    print(result)