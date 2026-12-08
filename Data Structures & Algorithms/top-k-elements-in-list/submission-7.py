import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        for num in nums:
            count[num] = count.get(num, 0)+1

        h = []

        for num, c in count.items():
            if len(h)==k:
                if c > h[0][0]:
                    heapq.heappushpop(h, (c, num))
            else:
                heapq.heappush(h, (c, num))

        for i in range(len(h)):
            h[i] = h[i][1]

        return h

