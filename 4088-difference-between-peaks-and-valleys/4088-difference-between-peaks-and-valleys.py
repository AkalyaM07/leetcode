class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        p=[]
        v=[]
        for i in range(1,len(nums)-1):
            if nums[i]>nums[i-1] and nums[i]>nums[i+1]:
                p.append(nums[i])
            elif nums[i]<nums[i-1] and nums[i]<nums[i+1]:
                v.append(nums[i])
        return sum(p)-sum(v)