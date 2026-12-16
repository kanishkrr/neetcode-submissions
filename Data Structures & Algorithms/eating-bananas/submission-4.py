import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right=1,max(piles)

        def timeItTakes(k):
            totalHours=0
            for pile in piles:
                totalHours += math.ceil(pile/k)
            return totalHours
        

        smallestMid=right
        while left <= right:

            mid = (left+right)//2

            if timeItTakes(mid)<=h:
                smallestMid = min(mid, smallestMid)
                right = mid-1
            else:
                left = mid+1

        return smallestMid

        

