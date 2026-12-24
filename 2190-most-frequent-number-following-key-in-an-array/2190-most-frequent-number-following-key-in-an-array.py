class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        d={}
        for i in range(1,len(nums)):
            if nums[i-1]==key:
                d[nums[i]]=d.get(nums[i],0)+1
        d=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        c=[]
        for k,v in d.items():
            c.append(k)
        return c[0]