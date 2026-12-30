class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        d={}
        s=s1+" "+s2
        d={}
        for i in s.split():
            d[i]=d.get(i,0)+1
        c=[]
        for k,v in d.items():
            if v==1:
                c.append(k)
        return c