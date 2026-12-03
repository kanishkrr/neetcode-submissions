class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        ans = []

        nums.sort()

        i = 0

        while i < len(nums):
            
            if i > 0 and nums[i-1] == nums[i]:
                i += 1
                continue

            target = 0 - nums[i]

            l = i + 1
            r = len(nums)-1

            while l < r:

                if nums[l] + nums[r] == target:
                    ans.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -=1

                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                        
                elif nums[l] + nums[r] > target:
                    r -= 1
                else:
                    l += 1

            i += 1

        return ans