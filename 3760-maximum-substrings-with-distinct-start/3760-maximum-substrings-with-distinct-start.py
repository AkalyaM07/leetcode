class Solution:
    def maxDistinct(self, s: str) -> int:
        t=set(s)
        l=len(t)
        return l