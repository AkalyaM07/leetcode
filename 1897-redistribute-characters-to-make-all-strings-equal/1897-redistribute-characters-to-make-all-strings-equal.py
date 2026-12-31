class Solution:
    def makeEqual(self, words: list[str]) -> bool:
        a=""
        for i in words:
            for j in i:
                a+=j
        c=[]
        for i in a:
            c.append(a.count(i))
        h=set(c)
        d=0
        for g in h:
            if g%len(words)!=0:
                return False
        return True