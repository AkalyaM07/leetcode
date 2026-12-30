class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        c=0
        t=0
        for i in nums:
            t+=i
            if t==0:
                c+=1
        return c