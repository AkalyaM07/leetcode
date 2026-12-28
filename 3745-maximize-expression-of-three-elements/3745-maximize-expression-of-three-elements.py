class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        nums.sort(reverse=True)
        c=nums[0]+nums[1]-nums[-1]
        return c