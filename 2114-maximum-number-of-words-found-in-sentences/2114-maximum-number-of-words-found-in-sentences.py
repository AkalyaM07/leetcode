class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        c=0
        for i in sentences:
            s=i.split()
            n=len(s)
            if n>c:
                c=n
        return c