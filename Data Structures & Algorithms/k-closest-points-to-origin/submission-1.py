class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        for point in points:
            heapq.heappush_max(h, (math.sqrt(point[0] ** 2 + point[1] ** 2), point))
            if len(h) > k:
                heapq.heappop_max(h)
        
        return [p for _, p in h]