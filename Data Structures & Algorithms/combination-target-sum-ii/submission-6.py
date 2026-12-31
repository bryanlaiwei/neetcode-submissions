class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        path, res = [], []
        candidates.sort()

        def dfs(i, add):
            if add == target: 
                res.append(path.copy())
                return
            
            for j in range(i, len(candidates)):
                if j == i or candidates[j] != candidates[j - 1]:
                    if candidates[j] + add > target: break
                    path.append(candidates[j])
                    dfs(j + 1, add + candidates[j])
                    path.pop()
        
        dfs(0, 0)
        return res