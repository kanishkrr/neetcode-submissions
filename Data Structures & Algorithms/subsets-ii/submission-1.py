class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)

        def backtrack(path, index):
            res.append(path[:])

            for i in range(index, n):
                if i > index:
                    if nums[i] != nums[i-1]:
                        path.append(nums[i])
                        backtrack(path, i+1)
                        path.pop()
                else:
                    path.append(nums[i])
                    backtrack(path, i+1)
                    path.pop()
            
        backtrack([], 0)
        return res