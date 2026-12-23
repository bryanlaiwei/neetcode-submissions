class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1, len(s) + 1):
            for word in wordDict:
                if 0 <= i - len(word) <= len(s) and dp[i - len(word)]:
                    # print(i - len(word))
                    # print(s[i - len(word) : i])
                    if s[i - len(word) : i] == word:
                        dp[i] = True
        
        print(dp)
        return dp[-1]