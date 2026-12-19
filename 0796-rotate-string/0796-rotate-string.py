class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if goal in s+s and len(s)==len(goal):
            return True
        else:
            return False