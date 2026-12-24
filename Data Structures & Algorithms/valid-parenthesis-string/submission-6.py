class Solution:
    def checkValidString(self, s: str) -> bool:
        minLeft, maxLeft = 0, 0

        for sign in s:
            if sign == '(':
                minLeft += 1
                maxLeft += 1
            
            elif sign == ')':
                minLeft -= 1
                maxLeft -= 1
            
            else:
                minLeft -= 1
                maxLeft += 1

            if maxLeft < 0: return False
            minLeft = max(minLeft, 0)
        
        return minLeft == 0
            
            
