class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path, res = [], []

        def isPalindrome(s, i, j):
            while i < j:
                if s[i] != s[j]: return False
                i, j = i + 1, j - 1
            return True

        def dfs(i):
            if i >= len(s): 
                res.append(path.copy())
                return

            for j in range(i + 1, len(s) + 1):
                if isPalindrome(s, i, j - 1):
                    path.append(s[i : j])
                    dfs(j)
                    path.pop()
                
        dfs(0)
        return res
        
