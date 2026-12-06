import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        for num in nums:
            count[num]=count.get(num, 0)+1

        h = []
        
        for key,value in count.items():

            if len(h)==k:
                freq = h[0][0]

                if freq < value:
                    heapq.heappop(h)
                    heapq.heappush(h, (value, key))
            else:
                heapq.heappush(h, (value, key))

        answer = []

        for num in h:
            answer.append(num[1])

        return answer

