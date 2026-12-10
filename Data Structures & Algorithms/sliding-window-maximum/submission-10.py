class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        vt,vt2 = 0,0
        m,m2 = -10000,-10000
        res = []

        for i in range(k):
            if m <= nums[i]:
                m = nums[i]
                vt = i
            if m2 <= nums[i] and nums[i] < m:
                m2 = nums[i]
                vt2 = i

        res.append(m)
        l =1 
        for r in range(k,len(nums)):
            if k == 1:
                res.append(nums[r])
                continue
            if vt == l-1:
                m = m2
                m2 = 0
                vt = vt2
            if nums[r] >= m:
                m = nums[r]
                vt = r
            res.append(m)
            if m2 <= nums[r] and nums[r] < m:
                m2 = nums[r]
                vt2 = r
            l += 1
        
        return res