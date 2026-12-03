class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # matrix is fully sorted. perform a binary search on the full matrix
        m = len(matrix) # number of rows
        n = len(matrix[0]) # number of columns

        # first lets check if any row contains the target
        left = 0
        right = m - 1

        while left <= right:
            middle = left + (right - left) // 2
            if target > matrix[middle][-1]:
                left = middle + 1
            elif target < matrix[middle][0]:
                right = middle - 1
            else:
                # if target exists, it must be in the current row
                l = 0
                r = n - 1
                while l <= r:
                    mid = l + (r - l) // 2
                    if target > matrix[middle][mid]:
                        l = mid + 1
                    elif target < matrix[middle][mid]:
                        r = mid - 1
                    else:
                        return True
                return False
        return False
        