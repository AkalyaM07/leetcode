class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        c=[]
        a=0
        for i in s.split():
            if i.isdigit():
                if int(i)>a:
                    a=int(i)
                else:
                    return False
        return True