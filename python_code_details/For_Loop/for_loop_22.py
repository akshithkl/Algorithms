nums = [1, 2, 3, 2]

seen = set()

for num in nums:
    if num in seen:
        print(True)
        break
    seen.add(num)
else:
    print(False)


# How for ... else works

# The else block runs only if the loop finishes normally.

# If break happens → else will NOT run
# If loop completes without break → else WILL run