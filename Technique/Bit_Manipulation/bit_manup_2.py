#  Count Set Bits in a Number (Brian Kernighan’s Algorithm)

def count_set_bits(n):
    count = 0
    while n:
        n &= (n - 1)  # Removes the rightmost set bit
        count += 1
    return count

print(count_set_bits(7))  # Output: 3 (Binary: 111)
print(count_set_bits(15)) # Output: 4 (Binary: 1111)

#  Time Complexity: O(log N) (Removes one bit at a time)