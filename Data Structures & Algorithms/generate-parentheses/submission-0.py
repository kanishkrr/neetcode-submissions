class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        
        def backtrack(path, openAmount, closedAmount):
            if openAmount == n and closedAmount == n:
                res.append(path)
                return
            elif openAmount == closedAmount:
                backtrack(path + "(", openAmount+1, closedAmount)
            elif openAmount == n:
                backtrack(path + ")", openAmount, closedAmount+1)
            else:
                backtrack(path + "(", openAmount+1, closedAmount)
                backtrack(path + ")", openAmount, closedAmount+1)

        backtrack("", 0, 0)
        return res