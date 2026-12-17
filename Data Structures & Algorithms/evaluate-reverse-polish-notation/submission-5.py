import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        lookup = {"+":1, "-":1, "*":1, "/":1}
        for t in tokens:
            if t in lookup:
                b=int(stack.pop())
                a=int(stack.pop())

                if t=="+":
                    stack.append(a+b)
                elif t=="-":
                    stack.append(a-b)
                elif t=="*":
                    stack.append(a*b)
                elif t=="/":
                    stack.append(a/b)
    
            else:
                stack.append(t)

        return int(stack[0])
                


