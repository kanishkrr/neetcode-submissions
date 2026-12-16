class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        #two binary searches to find the right array then the number
        left, right = 0, len(matrix)-1

        array=None
        while left<=right:       
            mid=(left+right)//2 #middle index
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                array=mid
                break
            elif target < matrix[mid][0]:
                right=mid-1
            else:
                left=mid+1

        if array is None:
            return False

        left,right = 0, len(matrix[array])-1

        while left<=right:
            mid=(left+right)//2

            if matrix[array][mid]==target:
                return True
            elif matrix[array][mid]>target:
                right=mid-1
            else:
                left=mid+1

        return False