
#  Print numbers from n to 1

def printtt_numbers(n):
    if n == 0:
        return
    print(n)
    printtt_numbers(n-1)

printtt_numbers(5)
# Output: 5 4 3 2 1


# Time Complexity: O(n)

# Space Complexity: O(n)