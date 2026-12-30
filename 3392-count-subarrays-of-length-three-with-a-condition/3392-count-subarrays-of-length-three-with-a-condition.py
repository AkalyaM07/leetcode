class Solution:
    def countSubarrays(self, nums: List[int]) -> int:
        c=0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)+1):
                if len(nums[i:j])==3:
                    if nums[i]+nums[i+2]==(nums[i+1])/2:
                        c+=1
        return c