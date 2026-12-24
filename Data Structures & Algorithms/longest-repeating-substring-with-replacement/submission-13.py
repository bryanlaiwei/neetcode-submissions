class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d, l, maxCount, res = {}, 0, 0, k

        for r in range(0, len(s)):
            if s[r] not in d: d[s[r]] = 1
            else: d[s[r]] += 1

            maxCount = max(maxCount, d[s[r]])

            if r - l + 1 - maxCount > k:
                while r - l + 1 - maxCount > k:
                    if d[s[l]] >= 1: d[s[l]] -= 1
                    else: d.pop(s[l])
                    l += 1
                maxCount = max(d.values())

            res = max(res, r - l + 1)
        
        return res