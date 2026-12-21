class Solution:
    def secondHighest(self, s: str) -> int:
        c=[]
        for i in s:
            if i.isdigit() and int(i) not in c:
                c.append(int(i))
        c.sort(reverse=True)
        if len(c)<=1:
            return -1
        else:
            return c[1]