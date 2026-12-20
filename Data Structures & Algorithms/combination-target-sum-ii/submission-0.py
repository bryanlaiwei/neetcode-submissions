class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, path = [], []
        candidates.sort()

        def dfs(i, add):
            if add == target: res.append(path.copy())
            
            for j in range(i, len(candidates)):
                if add + candidates[j] <= target:
                    if i != j and candidates[j] == candidates[j - 1]: continue
                    path.append(candidates[j])
                    dfs(j + 1, add + candidates[j])
                    path.pop()
        
        dfs(0, 0)
        return res