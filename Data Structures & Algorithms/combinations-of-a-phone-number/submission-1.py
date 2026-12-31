class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        d = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        path, res = [], []

        def dfs(i):
            if len(path) == len(digits): 
                if path: res.append(''.join(path))
                return
            
            digit = digits[i]
            for letter in d[digit]:
                path.append(letter)
                dfs(i + 1)
                path.pop()
        
        dfs(0)
        return res
        
