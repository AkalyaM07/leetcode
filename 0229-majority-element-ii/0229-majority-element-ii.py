class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        c=[]
        d={}
        n=len(nums)
        for i in nums:
            d[i]=d.get(i,0)+1
        for k,v in d.items():
            if v>n/3:
                c.append(k)
        return c