class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        for n in nums:
            count[n] = count.get(n, 0) + 1

        pairs = []

        for num, c in count.items():
            pairs.append((c, num))

        pairs = sorted(pairs, reverse=True)

        answer = []
        
        for i in range(k):
            answer.append(pairs[i][1])

        return answer

