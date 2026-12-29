class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        c=0
        for t,v in d.items():
            if v%k==0:
                for i in range(v):
                    c+=t
        return c
        