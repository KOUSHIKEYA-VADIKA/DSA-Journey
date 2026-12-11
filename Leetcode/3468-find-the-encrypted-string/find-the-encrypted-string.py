class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        l=list(s)
        result=list(s)
        for i in range(len(s)):
            result[i] = s[(i+k) % len(s)]
        return "".join(result)