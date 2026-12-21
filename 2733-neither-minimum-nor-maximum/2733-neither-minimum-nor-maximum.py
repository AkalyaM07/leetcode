class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        c=[]
        m=min(nums)
        ma=max(nums)
        for i in nums:
            if i!=m and i!=ma:
                c.append(i)
        if len(c)==0:
            return -1
        else:
            return c[0]