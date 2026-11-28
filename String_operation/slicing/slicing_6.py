num = ['1', '2', '3', '4', '5']
i = 3  # Example index
num = num[:i-2] + [str(8)] + num[i+1:]

print(num)  # Output: ['1', '8', '3', '5']