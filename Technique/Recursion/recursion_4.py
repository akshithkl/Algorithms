def recursive_sum(n):
    if n == 1:  # Base case: the sum of numbers up to 1 is 1
        return 1
    else:
        return n + recursive_sum(n - 1)  # Recursive case: add n to the sum of numbers up to (n-1)

# Test the function
num = 5
result = recursive_sum(num)
print(f"The sum of numbers from 1 to {num} is: {result}")
