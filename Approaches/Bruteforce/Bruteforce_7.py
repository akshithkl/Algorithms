# Brute Force Prime Check
# Time Complexity: O(n) - The loop iterates from 2 to n-1.
# Space Complexity: O(1) - Uses only a constant amount of extra space.

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# Example
num = 29
print(f"{num} is Prime?", is_prime(num))
