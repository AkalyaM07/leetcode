class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        a=[]
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for k,v in d.items():
            if v==1:
                a.append(k)
        return a