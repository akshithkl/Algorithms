def sliding_window(arr, k):
    window_sum = sum(arr[:k])  
    result = [window_sum]  

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]  
        result.append(window_sum)

    return result

arr = [2, 1, 5, 1, 3, 2]
k = 3
print(sliding_window(arr, k))  # Output: [8, 7, 9, 6]



# ⏱ Time Complexity:
# Initial Sum Calculation: sum(arr[:k]) takes O(k) time.

# Loop through remaining elements: The for loop runs (n - k) times, and each iteration does O(1) work (adding and subtracting one element).

# 🔹 Total Time Complexity: 𝑂(𝑘+(𝑛−𝑘))=𝑂(𝑛)O(k+(n−k))=O(n)
# 🧠 Space Complexity:
# Result List: Stores (n - k + 1) sums → O(n - k + 1)

# Other variables (window_sum, i) take constant space → O(1)

# 🔹 Total Space Complexity: 𝑂(𝑛−𝑘+1)≈𝑂(𝑛)O(n−k+1)≈O(n)

