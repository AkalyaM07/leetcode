class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        c=[]
        for i in range(1,n+1):
            c.append("Push")
            if i not in target:
                c.append("Pop")
            if i==target[-1]:
                break
        return c