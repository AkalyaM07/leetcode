class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        e=[]
        o=[]
        for i in range(len(nums)):
            if nums[i]%2==0:
                e.append(nums[i])
            else:
                o.append(nums[i])
        c=[]
        for i in range(len(nums)):
            if i%2==0:
                c.append(e[i//2])
            else:
                c.append(o[i//2])
        return c