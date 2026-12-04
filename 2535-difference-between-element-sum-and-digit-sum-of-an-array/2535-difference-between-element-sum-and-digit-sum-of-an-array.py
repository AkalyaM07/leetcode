class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        c=0
        d=0
        for i in nums:
            c+=i
            s=str(i)
            for j in s:
                d+=int(j)
        return c-d