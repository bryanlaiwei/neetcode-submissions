class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        tank, start, sumGas, sumCost = 0, 0, 0, 0
        for i in range(len(gas)):
            if tank + gas[i] < cost[i]: 
                tank, start = 0, (i + 1) % len(gas)
            else:
                tank += (gas[i] - cost[i])

            sumGas += gas[i]
            sumCost += cost[i]

        return start if sumCost <= sumGas else -1
        
