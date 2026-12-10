class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        for i in range(len(words)):
            if set(words[i]).issubset(allowed):
                c+=1
        return c