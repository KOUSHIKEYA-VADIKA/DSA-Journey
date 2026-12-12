class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        l=[None]*len(s)
        for i in range(len(s)):
            l[indices[i]] = s[i]
        return "".join(l)

            
