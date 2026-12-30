class Solution:
    def kthLargestNumber(self, nums: list[str], k: int) -> str:
        c=[]
        for i in nums:
            c.append(int(i))
        c.sort(reverse=True)
        for i in range(len(c)):
            if i+1==k:
                return str(c[i])