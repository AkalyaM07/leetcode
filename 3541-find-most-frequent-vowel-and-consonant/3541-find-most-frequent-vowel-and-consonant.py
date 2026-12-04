class Solution:
    def maxFreqSum(self, s: str) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        v=0
        c=0
        for i in d:
            if i in 'aeiou':
                v=max(v,d[i])
            else:
                c=max(c,d[i])
        return v+c