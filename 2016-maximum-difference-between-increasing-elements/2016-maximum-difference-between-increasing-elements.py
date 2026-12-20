class Solution:
    def maximumDifference(self, nums: list[int]) -> int:
        m=0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i<j and nums[j]-nums[i]>m:
                    m=nums[j]-nums[i]
        if m==0:
            return -1
        else:
            return m