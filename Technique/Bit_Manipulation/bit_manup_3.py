# Swap Two Numbers Without Using a Third Variable

def swap(a, b):
    print(f"Before Swap: a = {a}, b = {b}")
    a = a ^ b
    b = a ^ b
    a = a ^ b
    print(f"After Swap: a = {a}, b = {b}")

swap(3, 5)

#  Time Complexity: O(1)
#  Space Complexity: O(1) (No extra space used!)