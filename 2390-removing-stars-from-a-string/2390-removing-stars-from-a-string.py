class Solution:
    def removeStars(self, s: str) -> str:
        c=[]
        for i in range(len(s)):
            if len(c)>0 and s[i]=='*':
                c.pop()
            else:
                c.append(s[i])
        return "".join(c)