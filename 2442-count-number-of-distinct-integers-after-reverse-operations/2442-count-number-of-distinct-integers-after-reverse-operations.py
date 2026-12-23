class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        c=[]
        for i in range(len(nums)):
            c.append(nums[i])
        for i in range(len(nums)):
            s=str(c[i])[::-1]
            c.append(int(s))
        return len(set(c))