class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        nd = {}

        for i, num in enumerate(nums):

            complement = target - num

            if complement in nd:

                ans = [nd[complement], i]

                return ans

            else: 

                nd[num] = i
        