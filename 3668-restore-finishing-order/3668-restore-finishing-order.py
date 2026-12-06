class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        c=[]
        for i in order:
            if i in friends:
                c.append(i)
        return c