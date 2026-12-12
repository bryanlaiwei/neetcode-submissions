class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.h = nums
        heapq.heapify_max(nums)
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush_max(self.h, val)

        res = self.h[0]
        lst = []
        for _ in range(self.k):
            res = heapq.heappop_max(self.h)
            lst.append(res)
            print(self.h, lst, res)
        
        for i in lst:
            heapq.heappush_max(self.h, i)
        
        return res
