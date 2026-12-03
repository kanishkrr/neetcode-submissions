class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

        #binary search from 1 through max(piles) which is the highest k can be

        left = 1
        right = max(piles)
        lowestCount = right

        def hours(arr, k):
            total = 0
            for n in arr:
                s = math.ceil(n/k)
                total += s
            return total

        while left <= right:
            middle = (right + left)//2

            time = hours(piles, middle)

            if time <= h:
                lowestCount = min(lowestCount, middle)
                right = middle - 1
            else:
                left = middle + 1
        
        return lowestCount

                



