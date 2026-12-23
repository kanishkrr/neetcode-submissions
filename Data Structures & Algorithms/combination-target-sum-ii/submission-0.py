class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:

        nums.sort()
        res = []
        n = len(nums)

        def backtrack(path, total, index):
            if total == target:
                res.append(path[:])
                return

            if total > target:
                return
            
            for i in range(index, n):
                if i == index:
                    path.append(nums[i])
                    backtrack(path, total + nums[i], i+1)
                    path.pop()
                elif nums[i] != nums[i-1]:
                    path.append(nums[i])
                    backtrack(path, total + nums[i], i+1)
                    path.pop()
        
        backtrack([], 0, 0)
        return res
        