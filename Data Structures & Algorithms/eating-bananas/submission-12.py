class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high, res = 0, max(piles), 0

        while low <= high:
            mid, time = (low + high + 1) // 2, 0
            if mid == 0: break
            for pile in piles:
                time += pile // mid
                if pile % mid != 0: time += 1

            if time <= h:
                res = mid
                high = mid - 1
            else:
                low = mid + 1
        
        return res
