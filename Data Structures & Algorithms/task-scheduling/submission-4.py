class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d = deque()
        h = []
        count = {}
        res = 0

        for task in tasks:
            if task not in count: count[task] = 1
            else: count[task] += 1
        
        for val in count.values():
            heapq.heappush_max(h, val)
        
        while h or d:
            while d and d[0][1] <= res:
                heapq.heappush_max(h, d[0][0])
                d.popleft()

            if h:
                val = heapq.heappop_max(h)
                res += 1
                if val >= 2: d.append([val - 1, res + n])
            
            if not h and d: res = max(res, d[0][1])
        
        return res
            
            
        