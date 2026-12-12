class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        s=str(n)
        for i in range(len(s)):
            if int(s[0])!=x and int(s[i])==x:
                return True
        else:
            return False