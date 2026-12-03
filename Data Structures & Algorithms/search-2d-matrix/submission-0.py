class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        top = 0
        bottom = len(matrix)-1

        while top <= bottom:
            middle = (top + bottom)//2

            if target > matrix[middle][-1]:
                top = middle + 1

            elif target < matrix[middle][0]:
                bottom = middle - 1

            else:

                left = 0
                right = len(matrix[middle])-1

                while left <= right:
                    mid = (left+right)//2

                    if target > matrix[middle][mid]:
                        left = mid + 1
                    elif target < matrix[middle][mid]:
                        right = mid - 1
                    else:
                        return True

                return False

        return False


        