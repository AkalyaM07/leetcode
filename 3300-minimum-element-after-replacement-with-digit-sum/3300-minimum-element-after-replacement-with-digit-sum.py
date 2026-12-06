class Solution:
    def minElement(self, nums: List[int]) -> int:
        c=[]
        for i in nums:
            s=0
            for j in str(i):
                s+=int(j)
            c.append(s)
        return min(c)