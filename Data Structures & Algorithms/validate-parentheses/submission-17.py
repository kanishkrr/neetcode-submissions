class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        matching_pairs = {']':'[', '}':'{', ')':'('}
        
        for c in s:
            if c in matching_pairs and stack:
                if matching_pairs[c] != stack[-1]:
                    return False
                else:
                    stack.pop()
            elif c in matching_pairs:
                return False
            else:
                stack.append(c)
        
        if stack:
            return False
        return True