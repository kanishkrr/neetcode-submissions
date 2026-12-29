import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        #use a heap to keep track of the top k elements
        #in the heap, store tuples with the first item being frequency and the second being the number itself
        #return a list of the numbers in the heap
        
        counts = Counter(nums)
        h = []
        for key, v in counts.items():
            heapq.heappush(h, (v, key))
            if len(h)>k:
                heapq.heappop(h)
        return [key for v, key in h]

            