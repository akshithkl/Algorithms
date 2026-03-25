def bucket_sort(arr):
    if len(arr) == 0:
        return arr

    min_value = min(arr)
    max_value = max(arr)
    range_value = max_value - min_value

    # If all elements are same
    if range_value == 0:
        return arr

    num_buckets = len(arr)

    buckets = [[] for _ in range(num_buckets)]

    for num in arr:
        index = (num - min_value) * (num_buckets - 1) // range_value
        buckets[index].append(num)

    # Sort individual buckets
    for bucket in buckets:
        bucket.sort()

    # Merge buckets
    sorted_array = []
    for bucket in buckets:
        sorted_array.extend(bucket)

    return sorted_array


arr = [10, 22, 98, 123, 1, 401]
print("Original array:", arr)
sorted_arr = bucket_sort(arr)
print("Sorted array:", sorted_arr)


#Case	           Time Complexity	  Explanation
#Best Case	        O(n)	           Uniformly distributed data with few elements per bucket.
#Average Case	    O(n + k)	       n for distributing and collecting, k for sorting each bucket.
#Worst Case	        O(n²)	           All elements fall into the same bucket (inefficient sorting).

# Bucket Sort:       O(n + k) (Uses arrays for buckets and temporary storage)