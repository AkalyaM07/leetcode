class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        c=0
        s=0
        for i in str(n):
            for j in i:
                b=int(j)
                c+=b
                s+=b*b
        if s-c>=50:
            return True
        else:
            return False