class Solution:
    def findMin(self, nums: List[int]) -> int:

        left = 0
        right = len(nums)-1
        lowest = nums[0]

        while left < right:

            middle = (left+right)//2

            if nums[middle] > nums[right]:

                lowest = min(lowest,nums[middle])

                left=middle+1

            else:

                lowest = min(lowest,nums[middle])

                right = middle-1

            lowest = min(lowest,nums[middle],nums[left])


        return lowest
        

        