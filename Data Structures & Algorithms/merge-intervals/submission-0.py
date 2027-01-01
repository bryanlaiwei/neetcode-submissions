class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            curInterval = res[-1]
            newInterval = intervals[i]

            if not newInterval[0] > curInterval[1]:
                newInterval = [min(curInterval[0], newInterval[0]), max(curInterval[1], newInterval[1])]
                res.pop()
            
            res.append(newInterval)
        
        return res