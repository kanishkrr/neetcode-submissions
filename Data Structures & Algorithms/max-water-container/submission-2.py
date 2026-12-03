class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # use two pointers - we move from left to right

        left = 0
        right = len(heights)-1

        #in order to calculate the maxWater, its just (right - left) times min(heightL, heightR)

        maxWater = 0

        while left < right:
            water = (right - left)*min(heights[left], heights[right])
            maxWater = max(water, maxWater)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return maxWater

