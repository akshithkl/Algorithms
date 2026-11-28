def test_number(n):
    if n < 0:
        return "Negative"
    if n == 0:
        return "Zero"
    return "Positive"

print(test_number(-3))  # Output: Negative
print(test_number(0))   # Output: Zero
print(test_number(7))   # Output: Positive


# 4. Multiple returns – Early Exit with return