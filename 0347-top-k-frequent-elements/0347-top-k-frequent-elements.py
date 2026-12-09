class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        print(d)
        c=[]
        for j,v in d.items():
            c.append(j)
        f=[]
        if len(c)==1:
            for i in c:
                f.append(i)
        else:
            for i in range(k):
                f.append(c[i])
        return f