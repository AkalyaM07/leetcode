class Solution:
    def minimumFlips(self, n: int) -> int:
        c=0
        b=bin(n)[2:]
        s=b[::-1]
        for i in range(len(s)):
            if s[i]!=b[i]:
                c+=1
        return c