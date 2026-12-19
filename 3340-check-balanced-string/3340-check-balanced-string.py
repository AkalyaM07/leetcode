class Solution:
    def isBalanced(self, num: str) -> bool:
        t=0
        s=0
        for i in range(len(num)):
            if i%2==0:
                t+=int(num[i])
            else:
                s+=int(num[i])
        if t==s:
            return True
        else:
            return False