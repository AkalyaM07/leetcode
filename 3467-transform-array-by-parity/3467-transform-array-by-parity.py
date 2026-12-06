class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        c=[]
        for i in nums:
            if i%2==0:
                c.append(0)
            else:
                c.append(1)
        return sorted(c)