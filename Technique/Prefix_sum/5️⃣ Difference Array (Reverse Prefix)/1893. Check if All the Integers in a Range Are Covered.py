class Solution:
    def isCovered(self, ranges, left, right):
        # max value according to constraints
        covered = [False] * 51  # numbers 1..50

        for start, end in ranges:
            for i in range(start, end + 1):
                covered[i] = True

        # check all numbers in [left, right]
        for i in range(left, right + 1):
            if not covered[i]:
                return False
        return True

# Example
ranges = [[1,2],[3,4],[5,6]]
left, right = 2, 5
s = Solution()
print(s.isCovered(ranges, left, right))  # Output: True

# | Aspect               | Value                                                             |
# | -------------------- | ----------------------------------------------------------------- |
# | **Problem Type**     | Interval / Coverage / Array Marking                               |
# | **Array Type**       | Integer Array                                                     |
# | **Algorithm**        | Brute Force Marking / Prefix Sum (optional)                       |
# | **Approach**         | Mark all numbers covered, check if all in `[left,right]` are True |
# | **Technique**        | Array / Boolean Marking                                           |
# | **Time Complexity**  | O(n * range_max) → O(n) for small ranges                          |
# | **Space Complexity** | O(range_max) → O(1)                                               |
