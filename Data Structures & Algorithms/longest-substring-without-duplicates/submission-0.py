class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #two pointers, left and right
        #inside a for loop, right keeps on getting bigger and bigger
        #then another while loop inside that to keep shrinking left until no duplicates in the set

        left = 0
        seen = set()
        maxLength = 0

        for right, character in enumerate(s):

            while character in seen:

                seen.remove(s[left])
                left += 1

            seen.add(character)

            gap = right - left + 1

            maxLength = max(maxLength, gap)

        return maxLength





        
            
        