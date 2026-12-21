class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res, d, count, processing = [], Counter(s), 0, set()

        for i in range(len(s)):
            processing.add(s[i])
            d[s[i]] -= 1
            count += 1
            if d[s[i]] == 0: processing.remove(s[i])
            
            if not processing: 
                res.append(count)
                count = 0
        
        return res