class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        dict_nums = {}

        for num in nums:

            if dict_nums.get(num) == None:

                dict_nums[num] = 1

            else: 

                return True

        return False