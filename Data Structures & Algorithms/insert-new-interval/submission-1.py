class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        insertLocation = len(intervals)
        startTime = newInterval[0]

        for i in range(len(intervals)):

            if startTime < intervals[i][0]:
                insertLocation = i
                break

        intervals.insert(insertLocation, newInterval)

        result = [intervals[0]]

        for start, end in intervals[1:]:

            if result[-1][1] >= start:
                result[-1][1] = max(result[-1][1], end)
            else:
                result.append([start, end])

        return result
          

        
