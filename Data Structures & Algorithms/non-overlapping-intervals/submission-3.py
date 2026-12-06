class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort(key=lambda x:x[0])

        counter = 0
        
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:

            print(prevEnd)

            if prevEnd > start:
                counter += 1
                if prevEnd > end:
                    prevEnd = end
            else:
                prevEnd = end
        
        return counter

        