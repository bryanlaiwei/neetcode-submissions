class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d, res = deque(), 0
        count = Counter(tasks)
        h = list(count.values())
        heapq.heapify_max(h)
        
        while h or d:
            while d and d[0][1] <= res:
                heapq.heappush_max(h, d[0][0])
                d.popleft()

            if h:
                val = heapq.heappop_max(h)
                res += 1
                if val >= 2: d.append([val - 1, res + n])
            
            if not h and d: res = d[0][1]
        
        return res
            
            
        