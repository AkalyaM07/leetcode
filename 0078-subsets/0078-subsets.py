class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        a=[[]]
        for num in nums:
            n=len(a)
            for i in range(n):
                temp=a[i].copy()
                temp.append(num)
                a.append(temp)
        return a