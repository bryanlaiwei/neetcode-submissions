class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path, res = [], []

        def isPalindrome(s, l, r):
            while l < r:
                if s[l] != s[r]: return False
                l, r = l + 1, r - 1
            return True
        
        def dfs(i):
            if i == len(s):
                res.append(path.copy())
                return
            
            for j in range(i, len(s)):
                if isPalindrome(s, i, j):
                    newS = s[i:j + 1]
                    path.append(newS)
                    dfs(j + 1)
                    path.pop()
        
        dfs(0)
        return res