class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost): return -1

        tank, start, step = 0, 0, 0
        # while True:
        #     if step == len(gas): return i % len(gas)

        #     if tank + gas[i % len(gas)] < cost[i % len(gas)]: 
        #         tank, step = 0, 0
        #     else:
        #         tank += (gas[i % len(gas)] - cost[i % len(gas)])
        #         step += 1

        #     i += 1
        
        for i in range(len(gas)):

            if tank + gas[i] < cost[i]: 
                tank, step, start = 0, 0, (i + 1) % len(gas)
            else:
                tank += (gas[i] - cost[i])
                step += 1

        return start
        
