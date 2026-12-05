class Solution:
    def judgeCircle(self, moves: str) -> bool:
        l=0
        u=0
        for i in moves:
            if i=="L":
                l+=1
            elif i=='R':
                l-=1
            elif i=="U":
                u+=1
            elif i=="D":
                u-=1
        if l!=0 or u!=0:
            return False
        else:
            return True
