class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r=0,len(nums)-1
        if len(nums) == 1:
            if nums[0] == target:
                return 0
            else: 
                return -1

        if nums[l] < nums[r]:
            while l<=r:
                mid = (l+r)//2
                if nums[mid]<target:
                    l=mid+1
                elif nums[mid]>target:
                    r=mid-1
                else:
                    return mid

        while l<r:
            mid=(l+r)//2
            if nums[mid] < nums[r]:
                r=mid
            else:
                l=mid+1

        mid = r
        l, r = 0, len(nums) -1 
        if nums[l]<=target:
            l=0
            r=mid
        elif nums[r]>=target:
            r=len(nums)-1
            l=mid
        else:
            return -1
            
        while l<=r:
            mid = (l+r)//2
            if nums[mid]<target:
                l=mid+1
            elif nums[mid]>target:
                r=mid-1
            else:
                return mid
        return -1
