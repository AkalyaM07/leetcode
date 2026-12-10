class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        m=len(nums)//2
        a=nums[m]
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        if d[a]==1:
            return True
        else:
            return False