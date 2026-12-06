class Solution:
    def isValid(self, s: str) -> bool:

        correlation = {')':'(', '}':'{', ']':'['}

        stack = []

        for c in s:
            
            if c in correlation:
                if not stack or stack.pop()!=correlation[c]:
                    return False
            else:
                stack.append(c)

        if stack:
            return False

        return not stack
                