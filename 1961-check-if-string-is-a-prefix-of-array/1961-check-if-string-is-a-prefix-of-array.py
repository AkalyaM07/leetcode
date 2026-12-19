class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        b=""
        for i in range(len(words)):
            b+=words[i]
            if b==s:
                return True
        else:
            return False