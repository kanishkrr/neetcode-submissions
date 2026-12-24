class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        contains = set()
        res = []
        n = len(nums)

        def backtrack(path):
            if len(path)==n:
                res.append(path[:])
                return
            
            for num in nums:
                if num not in contains:
                    contains.add(num)
                    path.append(num)
                    backtrack(path)
                    path.pop()
                    contains.remove(num)

        backtrack([])
        return res