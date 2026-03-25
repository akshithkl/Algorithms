class Solution:
    def carPooling(self, trips, capacity):
        max_location = max(end for _, _, end in trips)
        passengers = [0] * (max_location + 1)

        # Apply difference array
        for num, start, end in trips:
            passengers[start] += num
            passengers[end] -= num

        # Check prefix sum
        current = 0
        for p in passengers:
            current += p
            if current > capacity:
                return False

        return True

# Example
trips = [[2,1,5],[3,3,7]]
capacity = 4
s = Solution()
print(s.carPooling(trips, capacity))  # Output: False


# | Aspect               | Value                                                                    |
# | -------------------- | ------------------------------------------------------------------------ |
# | **Problem Type**     | Interval / Difference Array / Event Simulation                           |
# | **Array Type**       | Integer Array                                                            |
# | **Algorithm**        | Difference Array / Prefix Sum / Event Sorting                            |
# | **Approach**         | Apply difference array for passengers, check prefix sum against capacity |
# | **Technique**        | Difference Array or Event Sorting                                        |
# | **Time Complexity**  | O(max_location + n) or O(n log n)                                        |
# | **Space Complexity** | O(max_location) or O(n)                                                  |
