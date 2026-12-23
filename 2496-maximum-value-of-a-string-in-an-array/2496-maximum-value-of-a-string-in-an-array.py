class Solution:
    def maximumValue(self, strs: list[str]) -> int:
        c=[]
        for i in strs:
            if i.isdigit():
                c.append(int(i))
            else:
                c.append(len(i))
        return max(c)