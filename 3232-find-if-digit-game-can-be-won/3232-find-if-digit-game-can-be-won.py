class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        c=[]
        d=[]
        for i in nums:
            if i<10:
                c.append(i)
            else:
                d.append(i)
        a=sum(c)
        b=sum(d)
        if a==b:
            return False
        else:
            return True