class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = stones
        heapq.heapify_max(h)

        while len(h) >= 2:
            biggest = heapq.heappop_max(h)
            secBiggest = heapq.heappop_max(h)

            remain = abs(biggest - secBiggest)
            if remain != 0: heapq.heappush_max(h, remain)
        
        return h[0] if h else 0