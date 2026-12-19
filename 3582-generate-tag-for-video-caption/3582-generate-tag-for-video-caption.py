class Solution:
    def generateTag(self, caption: str) -> str:
        c="#"
        caption=caption.split()
        if len(caption)==0:
            return c
        c+=caption[0].lower()
        b=""
        for i in range(1,len(caption)):
            b+=caption[i].capitalize()
        c+=b
        return c[0:100]