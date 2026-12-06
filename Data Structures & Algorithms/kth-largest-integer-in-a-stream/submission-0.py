import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.h = [] #max value is k
        self.k = k 

        for x in nums:
            if len(self.h)==self.k:
                smallest = self.h[0]
                if x > smallest:
                    heapq.heappop(self.h)
                    heapq.heappush(self.h, x)
            else:
                heapq.heappush(self.h, x)



    def add(self, val: int) -> int:

        if len(self.h)==self.k:
            smallest = self.h[0]
            if val>smallest:
                heapq.heappop(self.h)
                heapq.heappush(self.h, val)
        else:
            heapq.heappush(self.h, val)

        return self.h[0]
        
