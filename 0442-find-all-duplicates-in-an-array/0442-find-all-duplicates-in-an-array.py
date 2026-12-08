class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        c=[]
        for k,v in d.items():
            if v==2:
                c.append(k)
        return c