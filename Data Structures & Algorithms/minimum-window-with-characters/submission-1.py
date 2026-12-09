class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ct = {}
        cs = {}
        have = 0
        short = len(s)+1
        l = 0
        s_short = ""

        required = len(list(set(t)))
        for i in t:
            ct[i] = ct.get(i,0) + 1
        
        for r in range(len(s)):
            a = s[r]

            if a in ct:
                cs[a] = cs.get(a,0) + 1
                if cs[a] == ct[a]:
                    have += 1

            while have == required:
                if short > r-l+1:
                    short = r-l+1
                    s_short = s[l:r+1]

                if s[l] in ct:
                    cs[s[l]] -= 1
                    if cs[s[l]] < ct[s[l]]:
                        have -= 1

                l += 1
                
        return s_short
            

