import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        h = []
        for key, v in counts.items():
            heapq.heappush(h, (v, key))
            if len(h)>k:
                heapq.heappop(h)
        return [key for v, key in h]

            