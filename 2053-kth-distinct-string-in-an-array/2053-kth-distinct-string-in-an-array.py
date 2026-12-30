class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        c=[]
        for t,v in d.items():
            if v==1:
                c.append(t)
        for i in range(len(c)):
            if i+1==k:
                return c[i]
        else:
            return ""
