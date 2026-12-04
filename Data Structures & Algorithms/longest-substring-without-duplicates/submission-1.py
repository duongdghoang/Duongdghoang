class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l = 0
        seen = set()
        s_max = 0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])

            s_max = max(s_max, r - l + 1)
        return s_max 