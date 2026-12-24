class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        n = len(digits)
        if n==0:return []
        res = []
        d = {
            "2": ['a', 'b', 'c'], 
            "3": ['d', 'e', 'f'], 
            "4": ['g', 'h', 'i'], 
            "5": ['j', 'k', 'l'], 
            "6": ['m', 'n', 'o'], 
            "7": ['p', 'q', 'r', 's'], 
            "8": ['t', 'u', 'v'], 
            "9": ['w', 'x', 'y', 'z']
        }

        def backtrack(path, index):
            if len(path)==n:
                res.append(path)
                return

            for letter in d[digits[index]]:
                backtrack(path + letter, index+1)
        
        backtrack("", 0)
        return res
            

        
        