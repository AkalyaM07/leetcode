class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        c=""
        k=k%len(s)
        c+=s[k:]
        c+=s[:k]
        return c