class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        seen = set(nums)
        maxCount = 0
        for num in nums:
            if num-1 not in seen:
                start = num
                count = 1
                while start+1 in seen:
                    count+=1
                    start+=1
                maxCount=max(count,maxCount)

        return maxCount

                


        # use a set for seen

        #for each num, if not in the set, and i-1 is in the set, longest+=1 and then add it to the set