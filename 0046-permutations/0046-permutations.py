class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        r=[]
        p=[]
        def backtrack():
            if len(p)==len(nums):
                r.append(p.copy())
                return 
            for n in nums:
                if n not in p:
                    p.append(n)
                    backtrack()
                    p.pop()
        backtrack()
        return r