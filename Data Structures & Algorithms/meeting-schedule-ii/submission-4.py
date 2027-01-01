"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)
        h = []

        for i in range(0, len(intervals)):
            if h and h[0] <= intervals[i].start: heapq.heappop(h)
            heapq.heappush(h, intervals[i].end)
        
        return len(h)