class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        c=[]
        for i in nums:
            if i%2==0 and nums.count(i)==1:
                c.append(i)
        if len(c)==0:
            return -1
        else:
            return c[0]