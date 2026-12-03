class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        a=[]
        for i in s:
            p=i[::-1]
            a.append(p)
        return " ".join(a)