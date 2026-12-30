class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        path, res = [], []
        candidates.sort()

        def dfs(i, add):
            if add == target: res.append(path.copy())

            for j in range(i, len(candidates)):
                if add + candidates[j] > target: break

                if j == i or (j > i and candidates[j] != candidates[j - 1]):
                    path.append(candidates[j])
                    dfs(j + 1, add + candidates[j])
                    path.pop()  
        
        dfs(0, 0)
        return res