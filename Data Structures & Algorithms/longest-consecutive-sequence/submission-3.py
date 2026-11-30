class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longmax = 0

        for n in nums_set:
            a = n
            long = 1
            if n-1 not in nums_set:
                while a+1 in nums_set:
                    a += 1
                    long += 1
                longmax = max(long, longmax)
        return longmax
