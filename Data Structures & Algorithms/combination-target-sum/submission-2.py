class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sortedNums, res, path, add = sorted(nums), [], [], 0

        def dfs(i):
            nonlocal add

            if add >= target: 
                if add == target: res.append(path.copy())
                return

            for i in range(i, len(sortedNums)):
                if add + sortedNums[i] > target: break
                
                path.append(sortedNums[i])
                add += sortedNums[i]
                dfs(i)
                path.pop()
                add -= sortedNums[i]
        
        dfs(0)
        return res