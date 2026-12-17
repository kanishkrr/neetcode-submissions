class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        count = 0
        highest = 0
        times = sorted(zip(position, speed), reverse=True)
        for i in range(len(times)):
            arrival_time = (target-times[i][0])/times[i][1]
            times[i]=arrival_time
        stack = []
        for time in times:
            if time > highest:
                count+=1
                highest=time
        return count
