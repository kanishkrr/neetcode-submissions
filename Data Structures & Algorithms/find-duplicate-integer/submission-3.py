class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        slow, fast = 0, 0
        
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        start = 0
        while start != slow:
            start = nums[start]
            slow = nums[slow]
        return slow
