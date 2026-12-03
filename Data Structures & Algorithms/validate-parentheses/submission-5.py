class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        d = {')':'(', '}':'{', ']':'['}

        for c in s:
            if c in d:
                if len(stack)==0:
                    return False
                    
                if len(stack)>0:
                    if not stack.pop()==d[c]:
                        return False
            else:
                stack.append(c)

        if len(stack)>0:
            return False

        return True
            
        