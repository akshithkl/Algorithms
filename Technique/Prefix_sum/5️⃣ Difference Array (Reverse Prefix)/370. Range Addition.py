# 5️⃣ Difference Array (Reverse Prefix)

class Solution:
    def getModifiedArray(self, length, updates):

        # difference array
        diff = [0] * length

        # apply updates
        for start, end, val in updates:
            diff[start] += val

            if end + 1 < length:
                diff[end + 1] -= val

        # rebuild final array using prefix sum
        result = [0] * length
        result[0] = diff[0]

        for i in range(1, length):
            result[i] = result[i-1] + diff[i]

        return result