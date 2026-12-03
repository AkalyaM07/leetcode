class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        d={}
        a=[]
        for  i in nums:
            d[i]=d.get(i,0)+1
        for k,v in d.items():
            if v>1:
                a.append(k)
        if len(a)==0:
            return 0
        elif len(a)==1:
            return a[0]
        else:
            r=0
            for i in a:
                r^=i
            return r