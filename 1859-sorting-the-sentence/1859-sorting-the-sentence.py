class Solution:
    def sortSentence(self, s: str) -> str:
        arr=s.split()
        arr.sort(key=lambda x: int(x[-1]))
        c=[]
        for i in arr:
            c.append(i[:-1])
        return " ".join(c)