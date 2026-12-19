class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        c=[]
        for i in nums:
            s=str(i)
            m=max(s)
            t=""
            for j in s:
                t+=m
            c.append(int(t))
        return sum(c)