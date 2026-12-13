class Solution:
    def replaceDigits(self, s: str) -> str:
        c=""
        for i in range(len(s)):
            if s[i].isdigit():
                c+=chr(ord(s[i-1])+int(s[i]))
            else:
                c+=s[i]
        return c