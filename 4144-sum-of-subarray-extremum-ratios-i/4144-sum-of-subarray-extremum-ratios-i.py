class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        c=0
        for i in range(len(nums)):
            m=nums[i]
            mi=nums[i]
            for j in range(i,len(nums)):
                m=max(nums[j],m)
                mi=min(nums[j],mi)
                c+=m/mi
        return c