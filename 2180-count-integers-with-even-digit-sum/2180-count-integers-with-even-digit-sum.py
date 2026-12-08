class Solution:
    def countEven(self, num: int) -> int:
        c=0
        for i in range(1,num+1):
            if i<=num:
                d=0
                for j in str(i):
                    d+=int(j)
                if d%2==0:
                    c+=1
        return c