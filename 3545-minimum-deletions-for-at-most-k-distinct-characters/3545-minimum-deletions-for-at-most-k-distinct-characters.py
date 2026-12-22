class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        t=len(d)
        if t<=k:
            return 0
        p=sorted(d.values())
        c=t-k
        a=0
        for i in range(c):
            a+=p[i]
        return a