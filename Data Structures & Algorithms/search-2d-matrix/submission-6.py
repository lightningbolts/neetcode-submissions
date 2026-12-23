class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # m = len(matrix)
        # n = len(matrix[0])
        # top = 0
        # bot = m - 1
        # mid = math.floor((top + bot) / 2)

        # if not matrix:
        #     return False
        
        # # find row target is on
        # while top < bot:
        #     mid_num = matrix[mid][0] # first elem of row
        #     if mid_num == target:
        #         return True
        #     if mid_num < target and matrix[mid][n - 1] >= target:
        #         break
        #     elif mid_num > target:
        #         bot = mid - 1
        #     else:
        #         top = mid + 1
            
        #     mid = math.floor((top + bot) / 2)
        
        # # find col target is on
        # l = 0
        # r = n - 1
        # m = math.floor((l + r) / 2)

        # while l <= r:
        #     num_m = matrix[mid][m]
        #     if num_m == target:
        #         return True
        #     elif num_m < target:
        #         l = m + 1
        #     else:
        #         r = m - 1
            
        #     m = math.floor((l + r) / 2)
        
        # return False

        m = len(matrix)
        n = len(matrix[0])

        if not matrix or not matrix[0]:
            return False

        l = 0
        r = m * n - 1
        while l <= r:
            mid = (l + r) // 2
            val = matrix[mid // n][mid % n]
            if val == target:
                return True
            elif val < target:
                l = mid + 1
            else:
                r = mid - 1
        
        return False