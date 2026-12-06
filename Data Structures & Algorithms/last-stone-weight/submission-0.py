import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if len(stones)==1:
            return stones[0]
        
        h = []

        for x in stones:
            heapq.heappush(h, -x)

        while len(h)>1:
            x = -heapq.heappop(h) #biggest
            y = -heapq.heappop(h) #second biggest

            if x > y: 
                a = x - y
                heapq.heappush(h, -a)

        if h:
            return -h[0]

        return 0

        

