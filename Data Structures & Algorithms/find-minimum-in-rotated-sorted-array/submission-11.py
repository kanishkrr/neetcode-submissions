class Solution:
    def findMin(self, nums: List[int]) -> int:
        #if mid is greater than right, then minimum is on right side, if not minimum is on left side

        #if mid is greater than right, min is on right side
        #if mid is less than right, then the right side is sorted but min could also be mid
        #so check if mid is less than left
        left, right = 0, len(nums)-1

        while left < right:
            mid = (left+right)//2
            if nums[mid] > nums[right]:
                left=mid+1
            else:
                right=mid
        
        return nums[left]
            