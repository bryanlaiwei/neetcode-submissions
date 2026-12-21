class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        d = {}
        for i in range(len(s)):
            d[s[i]] = i

        target, count, res = d[s[0]], 0, []

        for i in range(len(s)):
            target = max(target, d[s[i]])
            count += 1

            if i == target: 
                res.append(count)
                count = 0
        
        return res