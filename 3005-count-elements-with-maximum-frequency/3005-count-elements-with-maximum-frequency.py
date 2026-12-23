class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        c=[]
        for k,v in d.items():
            c.append(v)
        f=max(c)
        t=0
        for i in range(len(c)):
            if c[i]==f:
                t+=c[i]
        return t