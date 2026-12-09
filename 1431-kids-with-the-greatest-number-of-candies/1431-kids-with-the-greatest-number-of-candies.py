class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        m=max(candies)
        c=[]
        for i in candies:
            if i+extraCandies>=m:
                c.append(True)
            else:
                c.append(False)
        return c