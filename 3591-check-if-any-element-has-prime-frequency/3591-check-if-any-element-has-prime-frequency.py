class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        c=[]
        for k,v in d.items():
            c.append(v)
        for j in c:
            t=0
            for i in range(1,int(j)+1):
                if j%i==0:
                    t+=1
            if t==2:
                return True
        else:
            return False