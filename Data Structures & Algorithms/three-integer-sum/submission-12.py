class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        #since its three values, start by sorting the array
        #then for each element, find the opposite element that is needed to make it 0
        #then, from i+1 to the end --> use two pointer approach to find the remaining problems
        #once the solution is found, don't stop
        #implement a while loop to ensure that you don't use the same numbers again (keeps incrementing if the previous element is the same)

        nums.sort()
        res=[]
        for i in range(len(nums)-2):
            left = i+1
            right = len(nums)-1

            if i>0 and nums[i-1]==nums[i]:
                continue

            while left < right:
                if nums[left]+nums[right]+nums[i]==0:
                    res.append([nums[i], nums[left], nums[right]])
                    left+=1
                    right-=1
                    
                    while nums[left] == nums[left-1] and left<right:
                        left+=1

                elif nums[left]+nums[right]+nums[i]>0:
                    right-=1
                else:
                    left+=1
        
        return res
            

