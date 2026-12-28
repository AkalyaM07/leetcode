class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        m=str(n)
        d={}
        for i in m:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:(x[1],x[0])))
        c=[]
        for k,v in d.items():
            c.append(k)
        return int(c[0])