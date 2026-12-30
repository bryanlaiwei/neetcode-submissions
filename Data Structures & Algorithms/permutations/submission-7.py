class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path, res = [], []

        def dfs(used):
            if len(path) == len(nums): 
                res.append(path.copy())
                return

            for num in nums:
                if num not in used:
                    path.append(num)
                    used.add(num)
                    dfs(used)
                    used.remove(num)
                    path.pop()
        
        dfs(set())
        return res