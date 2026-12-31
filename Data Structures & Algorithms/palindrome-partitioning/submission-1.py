class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path, res = [], []

        def isPalindrome(s):
            i, j = 0, len(s) - 1
            while i <= j:
                if s[i] != s[j]: return False
                i, j = i + 1, j - 1
            return True

        def dfs(i):
            if i >= len(s): 
                res.append(path.copy())
                return

            for j in range(i + 1, len(s) + 1):
                newS = s[i:j]
                if isPalindrome(newS):
                    path.append(newS)
                    dfs(j)
                    path.pop()
                
        dfs(0)
        return res
        
