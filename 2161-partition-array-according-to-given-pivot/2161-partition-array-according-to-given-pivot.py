class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        s=[]
        l=[]
        m=[]
        for i in nums:
            if i<pivot:
                s.append(i)
            elif i>pivot:
                l.append(i)
            else:
                m.append(i)
        return s+m+l