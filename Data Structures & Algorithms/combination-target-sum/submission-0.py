class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        path = []
        res = []

        def backtracking(current, num):
            
            if num == target:
                res.append(path[:])
            elif num < target:
                for i in range(current, len(nums)):
                    value = num + nums[i]
                    path.append(nums[i])
                    backtracking(i, value)
                    path.pop()

        backtracking(0, 0)

        return res
        