class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []
        n = len(nums)

        def backtrack(path, total, index):
            if total == target:
                res.append(path[:])
                return
            
            if total > target:
                return

            for i in range(index, n):
                path.append(nums[i])
                backtrack(path, total + nums[i], i)
                path.pop()
        
        backtrack([], 0, 0)
        return res
        