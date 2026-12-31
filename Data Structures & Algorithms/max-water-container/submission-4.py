class Solution:
    def maxArea(self, heights: List[int]) -> int:

        #simple two pointers problem
        #set the pointers to the end, use the basic area formula to calculate how much water exists
        #increment the side that is lower and keep going
        #use a tracker to keep track of the most amount, then return that at the end

        mostWater = 0

        left, right = 0, len(heights)-1

        while left<right:

            width = (right-left)
            water = width * min(heights[left], heights[right])
            mostWater = max(water, mostWater)

            if heights[right]>heights[left]:
                left+=1
            else:
                right-=1

        return mostWater