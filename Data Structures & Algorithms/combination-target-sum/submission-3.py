class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        #in order to not get the same numbers twice, it will be a hard cap at i
        n = len(nums)
        def backtrack(path, index, total):
            if total == target:
                res.append(path[:])
                return
            if total > target:
                return
            
            for i in range(index, n):
                path.append(nums[i])
                backtrack(path, i, total + nums[i])
                path.pop()
        
        backtrack([], 0, 0)
        return res