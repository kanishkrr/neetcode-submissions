from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.container = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.container[key].append((timestamp, value))

        #structure == container = {"alice":[(1, "bob"), (2, "cat")]}
        

    def get(self, key: str, timestamp: int) -> str:

        left = 0
        right = len(self.container[key])-1
        bestValue = ""

        while left <= right:

            middle = (left+right)//2
            stamp = self.container[key][middle][0]

            if stamp == timestamp: return self.container[key][middle][1]

            if stamp < timestamp:
                bestValue = self.container[key][middle][1]
                left = middle+1
            else:
                right=middle-1
            
        return bestValue

        
        
