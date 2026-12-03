class Solution:
    def search(self, nums: List[int], target: int) -> int:

        #SAVE FOR LATER -- PLEASE COMPLETE THIS FIRST THING TOMORROW MORNING ...
        
        left = 0
        right = len(nums)-1

        while left <= right:

            middle = (left+right)//2

            if nums[middle] < nums[right]:
                if nums[middle]==target: return middle

                if nums[middle] < target <= nums[right]:

                    left = middle+1

                else:

                    right = middle-1

            else: # nums[middle] > nums[right] so left half is sorted but could be right
                if nums[middle]==target: return middle

                if nums[left] <= target < nums[middle]:
                    right = middle-1

                else:
                    left = middle+1


        return -1