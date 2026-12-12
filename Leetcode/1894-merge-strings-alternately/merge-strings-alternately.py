class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l=[]
        length=len(word1)+len(word2)
        for i in range(length):
            if i<len(word1):
                l.append(word1[i])
            if i<len(word2):
                l.append(word2[i])
        return "".join(l)
        