class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        c=[]
        i=0
        while len(c)<=k:
            if i not in arr:
                c.append(i)
            i+=1
        return c[k]