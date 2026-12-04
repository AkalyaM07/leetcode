class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        s=nums[::-1]
        return nums + s