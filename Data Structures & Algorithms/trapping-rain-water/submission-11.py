class Solution:
    def trap(self, height: List[int]) -> int:
        
        i,lm,rm = 0,0,0
        j = len(height) - 1
        rain = 0
        while i<j:
            if height[i]<height[j]:

                if lm <= height[i]:
                    lm = height[i]
                else:
                    rain += lm - height[i]
                i+=1

            else:
                if rm <= height[j]:
                    rm = height[j]
                else:
                    rain += rm - height[j]
                j-=1
        
        return rain