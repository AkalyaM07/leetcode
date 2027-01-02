class Solution:
    def clearDigits(self, s: str) -> str:
        c=[]
        c.append(s[0])
        for i in range(1,len(s)):
            if s[i].isdigit():
                c.pop()
            else:
                c.append(s[i])
        if len(c)==0:
            return ""
        else:
            return "".join(c)