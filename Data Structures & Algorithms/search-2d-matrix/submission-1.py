class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = (len(matrix[0]) * len(matrix)) - 1

        while left <= right:
            middle = (left + right )// 2
            row = middle//len(matrix[0])
            column = middle%len(matrix[0])

            val = matrix[row][column]
            if val == target:
                return True
            
            elif val > target:
                right = middle - 1
            
            else:
                left = middle + 1
        
        return False
