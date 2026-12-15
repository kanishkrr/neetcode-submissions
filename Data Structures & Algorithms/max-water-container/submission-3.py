class Solution:
    def maxArea(self, heights: List[int]) -> int:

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