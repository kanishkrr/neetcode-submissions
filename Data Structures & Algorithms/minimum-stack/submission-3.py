class MinStack:

    def __init__(self):
        self.stack = [] # 1, 2, 0
        self.lowestSoFar = [] # 1, 1



    def push(self, val):
        self.stack.append(val)
        if not self.lowestSoFar:
            self.lowestSoFar.append(val)
        else:
            self.lowestSoFar.append(min(val, self.lowestSoFar[-1]))

    def pop(self):
        self.lowestSoFar.pop()
        self.stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.lowestSoFar[-1]
