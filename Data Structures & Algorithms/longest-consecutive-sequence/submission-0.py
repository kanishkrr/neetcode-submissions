class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        longest = 0
        seen = set(nums)

        for n in nums:
            if n-1 not in seen:
                i = 1
                while (n + i) in seen:
                    i += 1
                if i > longest:
                    longest = i
                    
        return longest

                

        
        