class Solution:
    def numPairsDivisibleBy60(self, time):
        count = 0
        freq = {}   # normal dictionary

        for t in time:
            rem = t % 60
            complement = (60 - rem) % 60   # handles remainder = 0

            # add existing complement pairs
            if complement in freq:
                count += freq[complement]

            # update remainder frequency
            if rem in freq:
                freq[rem] += 1
            else:
                freq[rem] = 1

        return count


# Example
time = [30, 20, 150, 100, 40]
s = Solution()
print(s.numPairsDivisibleBy60(time))  # Output: 3

# | Aspect               | Value                                                               |
# | -------------------- | ------------------------------------------------------------------- |
# | **Problem Type**     | Pair Counting / Modular Arithmetic                                  |
# | **Array Type**       | Integer Array                                                       |
# | **Algorithm**        | HashMap / Frequency Counting                                        |
# | **Approach**         | Compute remainders modulo 60, count pairs using complement (60 - r) |
# | **Technique**        | HashMap / Frequency Array                                           |
# | **Time Complexity**  | O(n) – iterate once                                                 |
# | **Space Complexity** | O(60) → O(1) – max 60 remainders                                    |
