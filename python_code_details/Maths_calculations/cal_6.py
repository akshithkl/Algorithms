# Check Palindrome Number

n = 121
temp = n
rev = 0

while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

print(n == rev)