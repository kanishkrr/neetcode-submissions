class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # so its kinda like binary search throughout the possible values of k

        # and we keep going to a lower value until k just doesn't work 

        leftK = 1
        rightK = max(piles)

        minSpeed = rightK

        def speed(k):
            counter = 0
            for num in piles:
                s = math.ceil(num / k)
                counter += s
            return counter

        while leftK <= rightK:

            mid = (leftK + rightK)//2

            if speed(mid) > h:
                leftK = mid+1
            else:
                minSpeed = mid
                rightK = mid-1

        return minSpeed

            






        

