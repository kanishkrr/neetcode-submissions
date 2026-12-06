class Solution:
    def isValid(self, s: str) -> bool:

        correlation = {')':'(', '}':'{', ']':'['}

        stack = []

        for c in s:
            
            if c in correlation:
                if stack and stack.pop()==correlation[c]:
                    continue
                return False
            else:
                stack.append(c)

        if stack:
            return False

        return True
                