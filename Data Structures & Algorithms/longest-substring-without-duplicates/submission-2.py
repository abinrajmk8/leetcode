class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        lastSeen= {}

        for r in range(len(s)):
            if s[r] in lastSeen:
                l = max(l, lastSeen[s[r]] + 1)
            res = max(res, r - l + 1)
            lastSeen[s[r]] = r
        return res
        