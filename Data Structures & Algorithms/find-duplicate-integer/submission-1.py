class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        slow = 0
        fast = 0
        while True:
            
            slow = nums[slow]
            fast = nums[fast]
            fast = nums[fast]

            if slow==fast:
                break
        
        pointer=0
        while nums[pointer] != nums[slow]:
            pointer=nums[pointer]
            slow=nums[slow]
        return nums[pointer]



        