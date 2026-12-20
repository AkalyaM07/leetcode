class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        a=""
        b=""
        c=""
        for i in firstWord:
            a+=str(ord(i)-ord('a'))
        for i in secondWord:
            b+=str(ord(i)-ord('a'))
        for i in targetWord:
            c+=str(ord(i)-ord('a'))
        if int(a)+int(b)==int(c):
            return True
        else:
            return False