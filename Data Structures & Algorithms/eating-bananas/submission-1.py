class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        k, mid = 0, 0
        while l<r:
            mid = (l+r) // 2
            k = 0
            for n in piles:
                k += (n + mid - 1) // mid
            if k <= h:
                r = mid 
            else:
                l = mid + 1
        
        return l
