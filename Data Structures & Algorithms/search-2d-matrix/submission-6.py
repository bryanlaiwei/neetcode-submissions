class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r, lst = 0, len(matrix) - 1, []
        while l <= r:
            mid = (l + r + 1) // 2
            if matrix[mid][0] <= target <= matrix[mid][-1]: 
                lst = matrix[mid]
                break
            elif target < matrix[mid][0]: r = mid - 1
            else: l = mid + 1
        
        l, r = 0, len(lst) - 1
        while l <= r:
            mid = (l + r + 1) // 2
            if lst[mid] == target: return True
            elif target < lst[mid]: r = mid - 1
            else: l = mid + 1
        
        return False