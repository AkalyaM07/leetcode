class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        c=0
        for k,v in d.items():
            if v==1:
                c+=k
        return c