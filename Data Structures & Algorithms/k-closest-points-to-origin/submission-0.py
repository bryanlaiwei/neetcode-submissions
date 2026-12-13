class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        for point in points:
            h.append((math.sqrt(point[0] ** 2 + point[1] ** 2), point))
        heapq.heapify_max(h)

        while len(h) > k:
            heapq.heappop_max(h)
        
        for i in range(len(h)):
            h[i] = h[i][1]
        
        return h