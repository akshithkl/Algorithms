# ✅ Using get() to count frequency

class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        for i, ch in enumerate(s):
            if freq.get(ch) == 1:
                return i

        return -1

s = "leetcode"
print(Solution().firstUniqChar(s))
