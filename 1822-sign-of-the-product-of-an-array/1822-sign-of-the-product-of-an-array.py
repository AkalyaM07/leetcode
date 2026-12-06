class Solution:
    def arraySign(self, nums: list[int]) -> int:
        c=1
        for i in nums:
            c*=i
        if c>0:
            return 1
        elif c<0:
            return -1
        else:
            return 0