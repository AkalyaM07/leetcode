class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        s=1
        while n>0:
            for i in str(n):
                s*=int(i)
            if s%t==0:
                return n
            s=1
            n+=1
            