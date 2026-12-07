class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l = 0
        md = 0
        long = 0

        for r in range(len(s)):
            count[s[r]] = count.get(s[r],0) + 1
            md = max(md, count[s[r]])

            while (r-l+1) - md > k:
                count[s[l]] -= 1
                l += 1
            
            long = max(long,r-l+1)

        return long