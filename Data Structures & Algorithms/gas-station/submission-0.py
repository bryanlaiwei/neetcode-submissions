class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost): return -1

        tank, i, step = 0, 0, 0
        while True:
            if step == len(gas): return i % len(gas)
            if step == 0 and gas[i % len(gas)] < cost[i % len(gas)]: i += 1
            elif tank + gas[i % len(gas)] < cost[i % len(gas)]: 
                i += 1
                tank = 0
                step = 0
            else:
                tank += (gas[i % len(gas)] - cost[i % len(gas)])
                i += 1
                step += 1
        
