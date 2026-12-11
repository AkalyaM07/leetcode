class Solution:
    def alternateDigitSum(self, n: int) -> int:
        c=0
        t=str(n)
        for i in range(len(t)):
            if i%2==0:
                c+=int(t[i])
            else:
                c-=int(t[i])
        return c