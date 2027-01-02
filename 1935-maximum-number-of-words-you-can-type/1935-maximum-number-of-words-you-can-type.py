class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        c=0
        for i in text.split():
            d=0
            for j in i:
                if j in brokenLetters:
                    d+=1
            if d==0:
                c+=1
        return c