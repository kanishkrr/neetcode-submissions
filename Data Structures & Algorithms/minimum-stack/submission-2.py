class MinStack:

    def __init__(self):
        self.stack = []
        self.minSoFar = []
        self.min = None
        

    def push(self, val: int) -> None:

        if self.min is None:
            self.min = val
        elif val < self.min:
            self.min = val

        self.minSoFar.append(self.min)
        self.stack.append(val)
        

    def pop(self) -> None:
        self.stack.pop()
        self.minSoFar.pop()
        if len(self.minSoFar)>0:
            self.min = self.minSoFar[-1]
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        if len(self.stack)==1:
            return self.stack[0]
        return self.min
        
