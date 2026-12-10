class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:(-x[1],x[0])))
        for k,v in d.items():
            if k%2==0:
                return k
        else:
            return -1
