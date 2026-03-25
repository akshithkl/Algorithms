# Remove Non-Digits from String

s = "sd12ab34"
digits = ""

for ch in s:
    if ch.isdigit():
        digits += ch

print(digits)