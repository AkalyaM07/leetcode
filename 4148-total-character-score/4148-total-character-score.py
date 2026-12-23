class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d={}
        s={}
        for i in word:
            d[i]=d.get(i,0)+1
        for i in range(len(chars)):
            s[chars[i]]=limits[i]
        d=dict(sorted(d.items()))
        s=dict(sorted(s.items()))
        t=[]
        f=[]
        for k,v in d.items():
            if k in s:
               t.append(v)
        for k,v in s.items():
            if k in d:
                f.append(v)
        c=0
        for i in range(len(t)):
            if t[i]<=f[i]:
                c+=t[i]
            else:
                c+=f[i]
        return c