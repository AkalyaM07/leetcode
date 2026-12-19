class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        c=0
        for i in range(len(nums)-1):
            a=sum(nums[i+1:])//len(nums[i+1:])
            if nums[i]>a:
                c+=1
        return c