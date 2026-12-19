class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in bulbs:
            d[i]=d.get(i,0)+1
        c=[]
        for k,v in d.items():
            if v%2==1:
                c.append(k)
        c.sort()
        return c