class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.h = nums
        heapq.heapify_max(nums)
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush_max(self.h, val)

        lst = []
        for _ in range(self.k):
            lst.append(heapq.heappop_max(self.h))
        
        res = lst[-1]

        for i in lst:
            heapq.heappush_max(self.h, i)
        
        return res
