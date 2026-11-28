# Modular inverse of 3 mod 11 is 4 because (3*4) % 11 == 1
def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return -1

print(mod_inverse(3, 11))  # Output: 4
