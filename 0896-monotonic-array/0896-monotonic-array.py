class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        a=sorted(nums)
        d=sorted(nums,reverse=True)
        if nums==a or nums==d:
            return True
        else:
            return False