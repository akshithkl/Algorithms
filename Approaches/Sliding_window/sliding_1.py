def max_sum_subarray(arr, k):
    if k > len(arr):
        return "Window size k is larger than array length"
    
    window_sum = sum(arr[:k])
    max_sum = window_sum  # Start with the first window's sum
    for i in range(len(arr) - k):
        window_sum = window_sum - arr[i] + arr[i + k]
        max_sum = max(max_sum, window_sum)
    return max_sum

arr = [2, 1, 5, 1, 1, 0]
k = 3
print(max_sum_subarray(arr, k))  

arr = [3, 1, 7]
k = 5
print(max_sum_subarray(arr, k))










# Definition: Maintains a window (subarray) that expands or contracts dynamically to find optimal solutions.
# 🔹 Best For: Problems involving subarrays, substrings, or sequences.
# 🔹 Time Complexity: O(N) (better than brute-force O(N²)).


# ✅ Time Complexity:
# sum(arr[:k]) – This takes O(k) time.

# The loop runs (n - k) times where n = len(arr), and each iteration does O(1) work.

# Total Time Complexity:𝑂(𝑘)+𝑂(𝑛−𝑘)=𝑂(𝑛)

# ✅ Time Complexity: O(n)

# ✅ Space Complexity:
# Only a few variables (window_sum, max_sum, i) are used.

# No extra data structures are created.

# ✅ Space Complexity: O(1)

