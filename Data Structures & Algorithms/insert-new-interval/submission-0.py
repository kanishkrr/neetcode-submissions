class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        if len(intervals)==0:
            return [newInterval]
        
        for i in range(len(intervals)):
            if  intervals[i][0]>newInterval[0]:
                intervals.insert(i, newInterval)
                break
            if i == len(intervals)-1:
                intervals.append(newInterval)

        result = [intervals[0]]

        for i in range(1, len(intervals)):

            if result[-1][1] >= intervals[i][0]:
                if result[-1][1] < intervals[i][1]:
                    result[-1][1] = intervals[i][1]
            else:
                result.append(intervals[i])

        return result

