class Solution:
    def convertDateToBinary(self, date: str) -> str:
        c=""
        for i in date.split("-"):
            
            b=bin(int(i))[2:]
            c+=b+"-"
        return c[:-1]