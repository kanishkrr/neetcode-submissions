class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res, seen = [], set()
        n = len(nums)

        def backtrack(path):
            if len(path) == n:
                res.append(path[:])
                return
            
            for num in nums:
                if num not in seen:
                    path.append(num)
                    seen.add(num)
                    backtrack(path)
                    path.pop()
                    seen.remove(num)
            
        backtrack([])
        return res
