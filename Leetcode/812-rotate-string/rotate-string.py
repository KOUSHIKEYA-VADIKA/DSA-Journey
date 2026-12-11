class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        k=s+s
        if len(s)!=len(goal):
            return False
        if goal in k :
            return True
        else:
            return False