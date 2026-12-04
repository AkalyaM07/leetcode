class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s=[]
        d={}
        for i in nums2:
            while s and i>s[-1]:
                x=s.pop()
                d[x]=i
            s.append(i)
        for i in s:
            d[i]=-1
        a=[]
        for i in nums1:
            a.append(d[i])
        return a