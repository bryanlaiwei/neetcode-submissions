class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        tank, start, diff = 0, 0, 0

        for i in range(len(gas)):
            if tank + gas[i] < cost[i]: 
                tank, start = 0, (i + 1) % len(gas)
            else: tank += (gas[i] - cost[i])

            diff += (gas[i] - cost[i])

        return start if diff >= 0 else -1
        
