import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        operators = {'+': operator.add, '-': operator.sub, '*':operator.mul, '/':lambda a, b: int(a/b)}

        for num in tokens:
            if num in operators:
                if len(stack)>1:
                    first = stack.pop()
                    second = stack.pop()
                    result = operators[num](second, first)
                    stack.append(result)
            else:
                stack.append(int(num))
        
        return stack[0]


        