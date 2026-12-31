class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        path, res = [], []
        candidates.sort()

        def dfs(i, add):
            if add == target:
                res.append(path.copy())
                return
            if i >= len(candidates): 
                return
            if add + candidates[i] > target:
                return

            path.append(candidates[i])
            dfs(i + 1, add + candidates[i])
            path.pop()

            jump = 1
            while i + jump < len(candidates) and candidates[i] == candidates[i + jump]:
                jump += 1
            dfs(i + jump, add)
        
        dfs(0, 0)
        return res
