class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        mid, tg = 0, 0
        l = 0
        m, n = len(matrix), len(matrix[0])
        r = m * n - 1

        while l <= r:
            mid = (l+r) // 2
            tg = matrix[mid // n][mid % n]
            if tg < target:
                l = mid + 1
            elif tg > target:
                r = mid - 1
            else:
                return True
        return False 