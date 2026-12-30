class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        d={}
        for i in words:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:(-x[1],x[0])))
        c=[]
        s=0
        for t,v in d.items():
            if s>=k:
                break
            else:
                c.append(t)
                s+=1
        return c