class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        #we are trying to find two numbers that add up to the target
        #we can solve by doing one loop through the array
        #for each num, we calculate the number that we need to reach the target (target - num) = need
        #if that needed number is in our dict, then we return 
        #if not, we save our current number to the dict and set the value to its index for quick lookup

        hist = {}
        for i,num in enumerate(nums):
            need = target-num
            if need in hist:
                return [hist[need], i]
            else:
                hist[num]=i

        