class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        s=str(n)
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        t=0
        for k,v in d.items():
            t+=int(k)*int(v)
        return t