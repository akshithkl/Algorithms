def rabin_karp(text, pattern, prime=101):
    n, m = len(text), len(pattern)
    base = 256
    hash_text, hash_pattern, h = 0, 0, 1  

    # Compute h = base^(m-1) % prime
    for i in range(m - 1):
        h = (h * base) % prime  

    # Compute initial hash values
    for i in range(m):
        hash_pattern = (base * hash_pattern + ord(pattern[i])) % prime
        hash_text = (base * hash_text + ord(text[i])) % prime

    # Slide the pattern over text
    for i in range(n - m + 1):  # O(n-m+1)
        if hash_pattern == hash_text:  # O(1) expected, O(m) worst case
            if text[i:i + m] == pattern:  # Verify match
                return i  

        # Compute next hash value
        if i < n - m:
            hash_text = (base * (hash_text - ord(text[i]) * h) + ord(text[i + m])) % prime
            if hash_text < 0:
                hash_text += prime  

    return -1  

print(rabin_karp("englishlifecycle", "ycle"))  