import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = Counter(nums)
        h = []
        for key, v in counts.items():
            if len(h)==k:
                if v > h[0][0]: #stores based on first value so (value, key)
                    heapq.heappushpop(h, (v, key))
            else:
                heapq.heappush(h, (v, key))
        
        res = []
        for v, key in h:
            res.append(key)

        return res

            