class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        minEnd, res = intervals[0][1], 0

        for i in range(1, len(intervals)):
            if intervals[i][0] == intervals[i - 1][0]:
                res += 1
                minEnd = min(minEnd, intervals[i][1])
            else:
                if intervals[i][0] < minEnd: 
                    res += 1
                    minEnd = min(minEnd, intervals[i][1])
                else: minEnd = intervals[i][1]
        
        return res