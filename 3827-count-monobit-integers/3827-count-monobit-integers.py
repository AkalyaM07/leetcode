class Solution:
    def countMonobit(self, n: int) -> int:
        c=0
        for i in range(n+1):
            s=bin(i)[2:]
            if len(set(s))==1:
                c+=1
        return c