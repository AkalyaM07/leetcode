class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        c=[]
        for i in range(left,right+1):
            d=[]
            s=str(i)
            for j in s:
                if j!='0':
                    if i%int(j)==0:
                        d.append(int(i))
            if len(d)==len(str(i)):
                c.append(i)
        return c