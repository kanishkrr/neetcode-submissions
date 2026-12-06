import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        h = []

        for num in nums:
            if len(h)==k:
                smallest = h[0]
                if num > smallest:
                    heapq.heappop(h)
                    heapq.heappush(h, num)
            else:
                heapq.heappush(h, num)

        return h[0]
        