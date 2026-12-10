class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for i in operations:
            a=i[0]
            b=i[1]
            nums[d[a]]=b
            d[b]=d[a]
        return nums