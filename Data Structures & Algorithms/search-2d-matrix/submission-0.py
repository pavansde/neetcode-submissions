class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        t = m*n
        l, r = 0, t-1
        while l <= r:
            mid = (l+r) // 2
            i = mid//n
            j = mid%n

            total = matrix[i][j]

            if total == target:
                return True
            elif total < target:
                l = mid+1
            else:
                r = mid-1
        return False