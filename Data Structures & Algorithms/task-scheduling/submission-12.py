class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d, h, t = deque(), list(Counter(tasks).values()), 0
        heapq.heapify_max(h)

        while h or d:
            while d and d[0][0] <= t:
                heapq.heappush_max(h, d[0][1])
                d.popleft()
            
            if h:
                count = heapq.heappop_max(h)
                if count > 1: d.append([t + n + 1, count - 1])
                t += 1
            
            if not h and d: t = max(t, d[0][0])
        
        return t