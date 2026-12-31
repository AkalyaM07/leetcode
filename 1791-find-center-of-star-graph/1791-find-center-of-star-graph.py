class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        c=[]
        for i in edges:
            c.append(i[0])
            c.append(i[1])
        t=0
        for i in c:
            if c.count(i)==len(edges):
                return i
            