class Solution:
    def minimumSum(self, num: int) -> int:
        n=sorted(str(num))
        a=int(n[0]+n[3])
        b=int(n[1]+n[2])
        return a+b