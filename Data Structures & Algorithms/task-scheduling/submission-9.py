class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d, res, h = deque(), 0, list(Counter(tasks).values())
        heapq.heapify_max(h)

        while d or h:
            while d and d[0][1] <= res:
                heapq.heappush_max(h, d[0][0])
                d.popleft()
            
            if h:
                if h[0] > 1: d.append([h[0] - 1, res + n + 1])
                heapq.heappop_max(h)
                res += 1
            
            if d and not h:
                res = max(res, d[0][1])
            
        return res