class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost): return -1
        tank, start = 0, 0

        for i in range(len(gas)):
            if tank + gas[i] < cost[i]:
                tank, start = 0, (i + 1) % len(gas)
            else: tank += gas[i] - cost[i]

        return start
