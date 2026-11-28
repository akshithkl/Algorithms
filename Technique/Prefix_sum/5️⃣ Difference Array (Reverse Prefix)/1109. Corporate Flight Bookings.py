class Solution:
    def corpFlightBookings(self, bookings, n):
        diff = [0] * n

        for first, last, seats in bookings:
            diff[first - 1] += seats
            if last < n:
                diff[last] -= seats

        # Build final answer using prefix sum
        for i in range(1, n):
            diff[i] += diff[i - 1]

        return diff

# Example
bookings = [[1,2,10],[2,3,20],[2,5,25]]
n = 5
s = Solution()
print(s.corpFlightBookings(bookings, n))  # Output: [10,55,45,25,25]


# | Aspect               | Value                                                                 |
# | -------------------- | --------------------------------------------------------------------- |
# | **Problem Type**     | Range Update / Difference Array / Prefix Sum                          |
# | **Array Type**       | Integer Array                                                         |
# | **Algorithm**        | Difference Array / Prefix Sum                                         |
# | **Approach**         | Increment start, decrement after end; compute prefix sum to get final |
# | **Technique**        | Difference Array (O(1) range update)                                  |
# | **Time Complexity**  | O(n + m) – n = flights, m = bookings                                  |
# | **Space Complexity** | O(n) – difference array                                               |
