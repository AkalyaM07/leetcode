class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        c=[]
        for k,v in d.items():
            c.append(v)
        if len(set(c))==len(c):
            return True
        else:
            return False