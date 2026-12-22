class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        c=0
        for i in range(len(nums)+1):
            for j in range(i+1,len(nums)+1):
                a=nums[i:j]
                b=sorted(nums[i:j])
                if a==b and len(set(a))==len(a):
                    f=sum(nums[i:j])
                    if f>c:
                        c=f
        return c