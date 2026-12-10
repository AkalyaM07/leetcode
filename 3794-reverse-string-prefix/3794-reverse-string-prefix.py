class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        c=""
        for i in range(k):
            c+=s[i]
        d=c[::-1]
        t=""
        for i in range(k,len(s)):
            t+=s[i]
        return d+t