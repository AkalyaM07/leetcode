class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        p=[]
        n=[]
        for i in nums:
            if i<0:
                n.append(i)
            else:
                p.append(i)
        c=[]
        for i in range(len(p)):
            c.append(p[i])
            c.append(n[i])
        return c