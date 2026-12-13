class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = stones
        heapq.heapify_max(h)

        while len(h) > 1:
            biggest = heapq.heappop_max(h)
            secBiggest = heapq.heappop_max(h)

            if biggest - secBiggest != 0:
                heapq.heappush_max(h, biggest - secBiggest)
        
        return h[0] if h else 0