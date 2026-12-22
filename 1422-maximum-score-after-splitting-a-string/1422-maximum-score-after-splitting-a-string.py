class Solution:
    def maxScore(self, s: str) -> int:
        c=[]
        for i in range(len(s)-1):
            a=s[:i+1]
            b=s[i+1:]
            d=a.count('0')+b.count('1')
            c.append(d)
        return max(c)