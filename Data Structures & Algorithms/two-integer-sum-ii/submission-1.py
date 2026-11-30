class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        m = 0
        n = len(numbers) - 1
        nums = []

        while m < n:
            a = numbers[m]
            b = numbers[n]
            if a + b > target:
                n -= 1
            elif a + b < target: 
                m += 1
            else:
                return [m+1, n+1]