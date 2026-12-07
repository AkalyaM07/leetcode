class Solution:
    def minMoves(self, nums: List[int]) -> int:
        a=[]
        m=max(nums)
        for i in nums:
            a.append(m-i)
        return sum(a)