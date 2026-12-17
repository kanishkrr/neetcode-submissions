class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        pairs = {"}":"{", "]":"[", ")":"("}

        for c in s:
            if not stack and c in pairs: #no stack + c is closing
                return False
            elif c in pairs: #stack + c is closing
                if pairs[c]==stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        if stack:
            return False
        return True

            